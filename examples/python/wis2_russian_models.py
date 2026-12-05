#!/usr/bin/env python3
"""Receive allowlisted Russian forecast GRIB via WIS2 (MQTT or saved WNM JSONL).

Dataset identity is the exact WCMP2 metadata_id AND its topic, never a country
substring. Downloads require ecCodes, Moscow centre 4 and forecast messages.
See docs/sources/russian-models.md for provenance, limitations and examples.
"""
from __future__ import annotations

import argparse
import base64
import binascii
import hashlib
import ipaddress
import json
import math
import os
from pathlib import Path
import queue
import re
import socket
import sqlite3
import ssl
import tempfile
import threading
import time
from datetime import datetime, timezone
from urllib.parse import unquote, urlencode, urljoin, urlsplit
import uuid

DEFAULT_CONFIG = Path(__file__).resolve().parents[1] / "config/wis2_russian_models.json"
MAX_WNM_BYTES = 8192
WNM_CONFORMANCE = "http://wis.wmo.int/spec/wnm/1/conf/core"
RECENT_ENDPOINT = "https://wis2-grep.weather.gc.ca/collections/wis2-notification-messages/items"
GRIB_MEDIA = {"application/grib", "application/grib2", "application/x-grib",
              "application/x-grib2", "application/vnd.wmo.grib", "application/octet-stream"}


class Rejected(ValueError):
    """A notification or product does not meet this receiver's policy."""


class DownloadError(RuntimeError):
    """A bounded download failed; it must remain eligible for a later retry."""


class NotForecast(Rejected):
    """A valid product is outside the positive-lead forecast-only selection."""


def emit(event: str, **fields) -> None:
    print(json.dumps({"event": event, **fields}, ensure_ascii=False), flush=True)


def load_config(path: Path) -> dict:
    config = json.loads(path.read_text(encoding="utf-8"))
    if config.get("schema_version") != 1:
        raise ValueError("configuration schema_version must be 1")
    if not isinstance(config.get("models"), dict) or not config["models"]:
        raise ValueError("configuration requires models")
    if not all(re.fullmatch(r"[a-z0-9-]+", key) for key in config["models"]):
        raise ValueError("model ids must be safe lowercase directory names")
    if not set(config.get("default_models", [])) <= set(config["models"]):
        raise ValueError("unknown default model")
    seen = set()
    for dataset in config.get("datasets", []):
        mid, centre = dataset["metadata_id"], dataset["centre_id"]
        if mid in seen or not mid.startswith(f"urn:wmo:md:{centre}:"):
            raise ValueError("duplicate or inconsistent metadata_id")
        seen.add(mid)
        if dataset["model"] not in config["models"]:
            raise ValueError("dataset refers to unknown model")
        topic = dataset["topic"]
        if (not topic.startswith(f"cache/a/wis2/{centre}/data/core/weather/prediction/forecast/")
                or any(c in topic for c in "#+") or topic.endswith("/")):
            raise ValueError("dataset requires an exact core forecast topic")
        if dataset.get("grib_centres") != [4]:
            raise ValueError("this receiver only accepts Moscow GRIB centre 4")
        if not dataset.get("forecast_processes") or not set(dataset["forecast_processes"]) <= {2, 3, 4, 5}:
            raise ValueError("only forecast generating-process types are allowed")
    if not seen:
        raise ValueError("configuration requires at least one dataset")
    for broker_id, broker in config.get("brokers", {}).items():
        if not re.fullmatch(r"[a-z0-9-]+", broker_id):
            raise ValueError("invalid broker id")
        if not re.fullmatch(r"[a-zA-Z0-9.-]+", broker.get("host", "")):
            raise ValueError("broker host must be a DNS name")
        if not 1 <= broker.get("port", 0) <= 65535 or broker.get("tls") is not True:
            raise ValueError("brokers require TLS and a valid port")
        if broker.get("transport", "tcp") not in {"tcp", "websockets"}:
            raise ValueError("unsupported MQTT transport")
    if not config.get("brokers"):
        raise ValueError("configuration requires brokers")
    download = config["download"]
    if not isinstance(download.get("allowed_hosts"), list) or not download["allowed_hosts"]:
        raise ValueError("download.allowed_hosts must be a nonempty list")
    if not set(download.get("allow_http_hosts", [])) <= set(download["allowed_hosts"]):
        raise ValueError("HTTP exceptions must also be allowlisted hosts")
    for host in download["allowed_hosts"]:
        if not re.fullmatch(r"[a-z0-9.-]+", host) or host == "localhost":
            raise ValueError("download hosts must be exact public DNS names")
        try:
            ipaddress.ip_address(host)
        except ValueError:
            pass
        else:
            raise ValueError("IP literals are not allowed as download hosts")
    return config


def selected_datasets(config: dict, models: str | None) -> list[dict]:
    selected = set(config["models"] if models == "all" else
                   (models.split(",") if models else config["default_models"]))
    if not selected or not selected <= set(config["models"]):
        raise ValueError("unknown model; use list to see available model ids")
    return [dataset for dataset in config["datasets"] if dataset["model"] in selected]


def topic_matches(topic: str, base: str) -> bool:
    """Match the exact documented dataset topic or a slash-delimited child."""
    return isinstance(topic, str) and not any(c in topic for c in "#+") and (
        topic == base or topic.startswith(base + "/"))


def dataset_topics(dataset: dict, channel: str = "both") -> list[str]:
    cached = dataset["topic"]
    origin = "origin/" + cached.removeprefix("cache/")
    return [cached] if channel == "cache" else [origin] if channel == "origin" else [cached, origin]


def _valid_geometry(geometry) -> bool:
    def point(value):
        return (isinstance(value, list) and len(value) in {2, 3}
                # Python integers are finite without conversion to a float;
                # math.isfinite(10**400) would raise OverflowError.
                and all(type(n) is int or (type(n) is float and math.isfinite(n)) for n in value)
                and -180 <= value[0] <= 180 and -90 <= value[1] <= 90)
    if geometry is None:
        return True
    if not isinstance(geometry, dict):
        return False
    coords = geometry.get("coordinates")
    if geometry.get("type") == "Point":
        return point(coords)
    return (geometry.get("type") == "Polygon" and isinstance(coords, list) and bool(coords)
            and all(isinstance(ring, list) and len(ring) >= 4 and ring[0] == ring[-1]
                    and all(point(p) for p in ring) for ring in coords))


def _timestamp(value) -> datetime:
    if not isinstance(value, str) or not re.fullmatch(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(?:\.\d+)?Z", value):
        raise Rejected("pubtime must be an RFC3339 UTC timestamp ending in Z")
    try:
        result = datetime.fromisoformat(value[:-1] + "+00:00")
    except ValueError as exc:
        raise Rejected("invalid pubtime") from exc
    if "T" not in value or result.utcoffset().total_seconds() != 0:
        raise Rejected("invalid pubtime")
    return result


def integrity_digest(integrity) -> tuple[str, bytes] | None:
    if integrity is None:
        return None
    if (not isinstance(integrity, dict) or not isinstance(integrity.get("method"), str)
            or integrity["method"] not in {"sha256", "sha384", "sha512"}):
        raise Rejected("unsupported integrity method (require SHA-256/384/512)")
    method = integrity["method"]
    try:
        digest = base64.b64decode(integrity.get("value", ""), validate=True)
    except (ValueError, TypeError, binascii.Error) as exc:
        raise Rejected("integrity.value must be a Base64 digest") from exc
    if len(digest) != hashlib.new(method).digest_size:
        raise Rejected("integrity digest has the wrong length")
    return method, digest


def validate_download_url(url: str, policy: dict, *, resolve: bool = False) -> str:
    if not isinstance(url, str) or not url:
        raise Rejected("download URL must be a nonempty string")
    try:
        parsed = urlsplit(url)
        host, port = parsed.hostname, parsed.port
    except (TypeError, ValueError) as exc:
        raise Rejected("invalid download URL") from exc
    if (parsed.scheme not in {"https", "http"} or not host or parsed.username
            or parsed.password or parsed.fragment or port not in {None, 443 if parsed.scheme == "https" else 80}
            or any(ord(c) < 33 for c in url)):
        raise Rejected("download URL must be ordinary HTTP(S) without credentials or fragments")
    if host not in policy["allowed_hosts"]:
        raise Rejected(f"download host is not allowlisted: {host}")
    prefixes = policy.get("path_prefixes", {}).get(host, [])
    if not prefixes or not any(parsed.path.startswith(prefix) for prefix in prefixes):
        raise Rejected("download URL path is not allowlisted")
    decoded_path = unquote(parsed.path)
    if "\\" in decoded_path or "\x00" in decoded_path or any(part in {".", ".."} for part in decoded_path.split("/")):
        raise Rejected("download path contains traversal or control characters")
    if parsed.scheme == "http" and host not in policy.get("allow_http_hosts", []):
        raise Rejected("HTTP requires an explicit per-host exception")
    try:
        literal = ipaddress.ip_address(host)
    except ValueError:
        literal = None
    if literal is not None or host == "localhost" or host.endswith(".localhost"):
        raise Rejected("IP literals and localhost are forbidden")
    if resolve:
        try:
            addresses = socket.getaddrinfo(host, port or (443 if parsed.scheme == "https" else 80),
                                           type=socket.SOCK_STREAM)
        except socket.gaierror as exc:
            # A configured HTTP(S) proxy can resolve a *fixed allowlisted* public
            # hostname on our behalf. Never permit arbitrary hosts this way.
            proxy_name = "HTTPS_PROXY" if parsed.scheme == "https" else "HTTP_PROXY"
            if not (os.environ.get(proxy_name) or os.environ.get(proxy_name.lower())):
                raise DownloadError("download DNS lookup failed") from exc
        else:
            if any(not ipaddress.ip_address(addr[4][0]).is_global for addr in addresses):
                raise Rejected("download DNS resolves to a non-public address")
    return host


def parse_notification(topic: str, raw: bytes | str | dict, datasets: list[dict],
                       policy: dict, *, channel: str = "both", max_bytes: int = 64 * 1024**2) -> dict:
    if isinstance(raw, dict):
        try:
            raw = json.dumps(raw, separators=(",", ":"), ensure_ascii=False, allow_nan=False).encode("utf-8")
        except (ValueError, TypeError, UnicodeError, RecursionError) as exc:
            raise Rejected("invalid JSON notification structure") from exc
    elif isinstance(raw, str):
        try:
            raw = raw.encode("utf-8")
        except UnicodeError as exc:
            raise Rejected("invalid Unicode notification") from exc
    if not isinstance(raw, bytes) or len(raw) > MAX_WNM_BYTES:
        raise Rejected("WNM exceeds 8192 bytes")
    def unique_object(pairs):
        result = {}
        for key, value in pairs:
            if key in result:
                raise Rejected("duplicate JSON property")
            result[key] = value
        return result
    def invalid_constant(value):
        raise Rejected("non-finite JSON number")
    try:
        message = json.loads(raw, object_pairs_hook=unique_object, parse_constant=invalid_constant)
        # JSON escape sequences can decode to isolated UTF-16 surrogates even
        # when the wire bytes themselves are valid UTF-8. Reject these before
        # hashing identifiers, emitting logs or writing a provenance file.
        json.dumps(message, ensure_ascii=False, allow_nan=False).encode("utf-8")
    except (ValueError, UnicodeError, RecursionError) as exc:
        raise Rejected("invalid UTF-8 JSON notification") from exc
    if not isinstance(message, dict) or message.get("type") != "Feature":
        raise Rejected("WNM must be a GeoJSON Feature")
    if "geometry" not in message or not _valid_geometry(message["geometry"]):
        raise Rejected("invalid WNM geometry")
    try:
        uuid.UUID(message["id"])
    except (KeyError, ValueError, TypeError, AttributeError) as exc:
        raise Rejected("WNM id must be a UUID") from exc
    conforms = message.get("conformsTo")
    if "version" in message:
        if "conformsTo" in message or message["version"] != "v04":
            raise Rejected("unsupported WNM version/conformance")
    elif not isinstance(conforms, list) or WNM_CONFORMANCE not in conforms:
        raise Rejected("missing WNM conformance")
    props = message.get("properties")
    if not isinstance(props, dict):
        raise Rejected("WNM requires properties")
    for key in ("data_id", "metadata_id", "pubtime"):
        if not isinstance(props.get(key), str) or not props[key]:
            raise Rejected(f"notification requires a nonempty {key}")
    _timestamp(props["pubtime"])
    dataset = next((d for d in datasets if d["metadata_id"] == props["metadata_id"]), None)
    if dataset is None or not any(topic_matches(topic, t) for t in dataset_topics(dataset, channel)):
        raise Rejected("dataset metadata_id and topic do not match the selected allowlist")
    if "topic" in props and props["topic"] != topic:
        raise Rejected("embedded notification topic disagrees with transport topic")
    integrity = integrity_digest(props.get("integrity"))
    links = message.get("links")
    if not isinstance(links, list):
        raise Rejected("WNM requires links")
    candidates = [link for link in links if isinstance(link, dict)
                  and isinstance(link.get("rel"), str) and link["rel"] in {"canonical", "update"}
                  and str(link.get("type", "")).lower().split(";", 1)[0] in GRIB_MEDIA]
    if not candidates:
        raise Rejected("no canonical/update GRIB or binary data link")
    # Updates have priority if a publisher advertises both link relations.
    candidates.sort(key=lambda link: link["rel"] != "update")
    selected = None
    for link in candidates:
        try:
            host = validate_download_url(link.get("href"), policy)
            if "length" in link and (type(link["length"]) is not int or not 0 < link["length"] <= max_bytes):
                raise Rejected("advertised product length exceeds the download bound")
            if urlsplit(link["href"]).scheme == "http" and integrity is None:
                raise Rejected("HTTP products require a verified strong WNM checksum")
            selected = link, host
            break
        except Rejected:
            if len(candidates) == 1:
                raise
    if selected is None:
        raise Rejected("no acceptable download link")
    link, host = selected
    # WMO requires pubtime to change when a data_id is corrected. Cache URLs and
    # notification UUIDs can differ across services; they are not revision keys.
    key_fields = [props["metadata_id"], props["data_id"], props["pubtime"]]
    key = hashlib.sha256(json.dumps(key_fields, ensure_ascii=False).encode()).hexdigest()
    return {"key": key, "dataset": dataset, "message": message, "link": link,
            "host": host, "topic": topic, "integrity": integrity}


def grib_frames(path: Path) -> list[tuple[int, int]]:
    """Validate complete GRIB frames, optionally inside one WMO GTS bulletin."""
    total, frames = path.stat().st_size, []
    with path.open("rb") as stream:
        offset = 0
        prefix = stream.read(min(512, total))
        if prefix.startswith(b"\x01"):
            # ICON-Ru is disseminated as a GRIB payload inside this bounded GTS
            # envelope. Arbitrary leading/trailing bytes remain unacceptable.
            envelope = re.match(rb"\x01\r\r\n(?:[0-9]{3}\r\r\n)?[A-Z]{4}[0-9]{2} [A-Z]{4} [0-9]{6}(?: [A-Z]{3})?\r\r\n", prefix)
            if not envelope:
                raise Rejected("unrecognised WMO GTS bulletin header")
            offset = envelope.end()
            stream.seek(max(0, total - 4))
            if stream.read(4) != b"\r\r\n\x03":
                raise Rejected("missing WMO GTS bulletin trailer")
            total -= 4
        while offset < total:
            if len(frames) >= 10000:
                raise Rejected("too many GRIB messages in one product")
            stream.seek(offset)
            header = stream.read(16)
            if len(header) < 8 or header[:4] != b"GRIB":
                raise Rejected("product contains non-GRIB bytes")
            edition = header[7]
            if edition == 2 and len(header) == 16:
                size = int.from_bytes(header[8:16], "big")
                minimum = 20
            elif edition == 1:
                size = int.from_bytes(header[4:7], "big")
                minimum = 12
            else:
                raise Rejected("unsupported GRIB edition")
            if size < minimum or offset + size > total:
                raise Rejected("truncated or invalid GRIB message length")
            stream.seek(offset + size - 4)
            if stream.read(4) != b"7777":
                raise Rejected("missing GRIB end marker")
            frames.append((offset, size))
            offset += size
    if not frames:
        raise Rejected("empty GRIB product")
    return frames


def validate_grib(path: Path, dataset: dict) -> dict:
    try:
        import eccodes
    except ImportError as exc:
        raise DownloadError("ecCodes is required for downloads; install requirements-examples.txt") from exc
    frames = grib_frames(path)
    records = []
    with path.open("rb") as stream:
        for offset, length in frames:
            stream.seek(offset)
            handle = None
            try:
                handle = eccodes.codes_grib_new_from_file(stream)
                if handle is None or eccodes.codes_get_message_size(handle) != length:
                    raise Rejected("ecCodes did not decode the complete GRIB message")
                centre = eccodes.codes_get_long(handle, "centre")
                if centre not in dataset["grib_centres"]:
                    raise Rejected("GRIB centre is not Moscow")
                edition = eccodes.codes_get_long(handle, "edition")
                if edition == 2:
                    process = eccodes.codes_get_long(handle, "typeOfGeneratingProcess")
                    if process not in dataset["forecast_processes"]:
                        raise NotForecast("GRIB message is not an allowed forecast process")
                else:
                    process = None
                    if eccodes.codes_get(handle, "dataType") not in {"fc", "cf", "pf"}:
                        raise NotForecast("GRIB1 message is not a forecast")
                # +0 fields represent the initial state, not a positive-lead forecast.
                if eccodes.codes_get_double(handle, "endStep") <= 0:
                    raise NotForecast("zero-lead initial/analysis fields are excluded")
                if dataset.get("generating_process_ids") and eccodes.codes_get_long(
                        handle, "generatingProcessIdentifier") not in dataset["generating_process_ids"]:
                    raise Rejected("unexpected generating process identifier")
                # Force unpacking; a syntactically framed but damaged payload must fail.
                if not 0 < eccodes.codes_get_long(handle, "numberOfValues") <= 10_000_000:
                    raise Rejected("decoded GRIB grid exceeds the 10-million-value bound")
                values = eccodes.codes_get_values(handle)
                if len(values) == 0:
                    raise Rejected("GRIB contains no grid values")
                records.append({"edition": edition, "centre": centre, "forecast_process": process,
                                "generating_process_id": eccodes.codes_get_long(handle, "generatingProcessIdentifier"),
                                "short_name": str(eccodes.codes_get(handle, "shortName")),
                                "level": eccodes.codes_get(handle, "level"),
                                "step": str(eccodes.codes_get(handle, "stepRange"))})
            except Rejected:
                raise
            except Exception as exc:
                raise Rejected(f"ecCodes rejected GRIB ({type(exc).__name__})") from exc
            finally:
                if handle is not None:
                    eccodes.codes_release(handle)
    return {"message_count": len(records), "messages": records}


def file_sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def download_product(notice: dict, target: Path, policy: dict, *, max_bytes: int,
                     timeout: float = 30, retries: int = 2, deadline: float | None = None) -> dict:
    try:
        import requests
    except ImportError as exc:
        raise DownloadError("requests is required for downloads") from exc
    last_error = "download did not start"
    for attempt in range(retries + 1):
        if deadline is not None and time.monotonic() >= deadline:
            raise DownloadError("download deadline reached")
        try:
            with requests.Session() as session:
                # Keep normal proxy routing, but never attach ~/.netrc credentials.
                session.auth = lambda request: request
                url = notice["link"]["href"]
                for redirect_count in range(6):
                    validate_download_url(url, policy, resolve=True)
                    remaining = timeout if deadline is None else min(timeout, max(.1, deadline - time.monotonic()))
                    response = session.get(url, stream=True, allow_redirects=False,
                                           timeout=(min(5, remaining), remaining),
                                           headers={"Accept-Encoding": "identity", "User-Agent": "weather-source-wis2/1"})
                    if response.status_code in {301, 302, 303, 307, 308}:
                        location = response.headers.get("Location")
                        response.close()
                        if not location or redirect_count == 5:
                            raise DownloadError("missing redirect target or too many redirects")
                        next_url = urljoin(url, location)
                        if urlsplit(url).scheme == "https" and urlsplit(next_url).scheme != "https":
                            raise Rejected("HTTPS downgrade redirect rejected")
                        url = next_url
                        continue
                    break
                with response:
                    if response.status_code != 200:
                        raise DownloadError(f"HTTP status {response.status_code}")
                    if response.headers.get("Content-Encoding", "identity").lower() not in {"identity", ""}:
                        raise Rejected("compressed HTTP transfer is not supported")
                    length = response.headers.get("Content-Length")
                    if length is not None and (not length.isdigit() or int(length) > max_bytes):
                        raise Rejected("HTTP Content-Length exceeds the download bound")
                    checksum = hashlib.new(notice["integrity"][0]) if notice["integrity"] else None
                    sha256, size = hashlib.sha256(), 0
                    with target.open("wb") as output:
                        for chunk in response.iter_content(chunk_size=65536):
                            if deadline is not None and time.monotonic() >= deadline:
                                raise DownloadError("download deadline reached")
                            if not chunk:
                                continue
                            size += len(chunk)
                            if size > max_bytes:
                                raise Rejected("stream exceeds the download bound")
                            output.write(chunk)
                            sha256.update(chunk)
                            if checksum:
                                checksum.update(chunk)
                        output.flush()
                        os.fsync(output.fileno())
                    if size == 0 or (length is not None and size != int(length)):
                        raise DownloadError("empty or truncated HTTP body")
                    if "length" in notice["link"] and size != notice["link"]["length"]:
                        raise Rejected("product length differs from the WNM")
                    if checksum and checksum.digest() != notice["integrity"][1]:
                        raise Rejected("WNM integrity checksum does not match")
                    return {"bytes": size, "sha256": sha256.hexdigest(), "download_host": urlsplit(url).hostname,
                            "integrity_verified": checksum is not None}
        except Rejected:
            target.unlink(missing_ok=True)
            raise
        except (requests.RequestException, DownloadError, OSError) as exc:
            target.unlink(missing_ok=True)
            # Third-party exception text can contain a signed URL or proxy password.
            last_error = str(exc) if isinstance(exc, DownloadError) else type(exc).__name__
            if attempt < retries:
                delay = min(2**attempt, max(0, deadline - time.monotonic())) if deadline else 2**attempt
                if delay:
                    time.sleep(delay)
    raise DownloadError(last_error)


class Receiver:
    def __init__(self, config: dict, datasets: list[dict], output: Path, *, inspect: bool = False,
                 channel: str = "both", max_bytes: int = 64 * 1024**2,
                 timeout: float = 30, retries: int = 2, deadline: float | None = None):
        self.config, self.datasets, self.output = config, datasets, output
        self.inspect, self.channel, self.max_bytes = inspect, channel, max_bytes
        self.timeout, self.retries, self.deadline = timeout, retries, deadline
        self.stats = {"received": 0, "accepted": 0, "rejected": 0, "duplicates": 0,
                      "downloaded": 0, "filtered_products": 0, "failed": 0}
        self.db = None
        if not inspect:
            try:
                import eccodes  # noqa: F401 -- fail before connecting if decoder is missing
            except ImportError as exc:
                raise DownloadError("ecCodes is required for downloads; use --inspect for notifications only") from exc
            output.mkdir(parents=True, exist_ok=True)
            self.db = sqlite3.connect(output / "state.sqlite3", timeout=5)
            self.db.execute("CREATE TABLE IF NOT EXISTS products (revision TEXT PRIMARY KEY, path TEXT NOT NULL, sha256 TEXT NOT NULL)")
            self.db.commit()

    def close(self):
        if self.db is not None:
            self.db.close()

    def handle(self, topic: str, payload, broker: str = "replay") -> str:
        self.stats["received"] += 1
        try:
            notice = parse_notification(topic, payload, self.datasets, self.config["download"],
                                        channel=self.channel, max_bytes=self.max_bytes)
        except Rejected as exc:
            self.stats["rejected"] += 1
            emit("rejected", reason=str(exc), broker=broker)
            return "rejected"
        self.stats["accepted"] += 1
        fields = {"model": notice["dataset"]["model"], "revision": notice["key"], "broker": broker}
        if self.inspect:
            emit("notification", **fields, metadata_id=notice["dataset"]["metadata_id"],
                 pubtime=notice["message"]["properties"]["pubtime"], download_host=notice["host"],
                 cache=notice["message"]["properties"].get("cache", True))
            return "accepted"
        temporary = None
        try:
            # One worker per receiver. BEGIN IMMEDIATE also serializes two local
            # processes accidentally sharing an output directory.
            self.db.execute("BEGIN IMMEDIATE")
            row = self.db.execute("SELECT path, sha256 FROM products WHERE revision=?", (notice["key"],)).fetchone()
            if (row and (self.output / row[0]).is_file()
                    and (self.output / row[0]).with_suffix(".json").is_file()
                    and file_sha256(self.output / row[0]) == row[1]):
                self.db.rollback()
                self.stats["duplicates"] += 1
                emit("duplicate", **fields)
                return "duplicate"
            model_dir = self.output / notice["dataset"]["model"]
            model_dir.mkdir(parents=True, exist_ok=True)
            fd, filename = tempfile.mkstemp(prefix=".download-", suffix=".part", dir=model_dir)
            os.close(fd)
            temporary = Path(filename)
            transfer = download_product(notice, temporary, self.config["download"], max_bytes=self.max_bytes,
                                        timeout=self.timeout, retries=self.retries, deadline=self.deadline)
            grib = validate_grib(temporary, notice["dataset"])
            destination = model_dir / (notice["key"] + ".grib")
            manifest = {"received_at": datetime.now(timezone.utc).isoformat(), "broker": broker,
                        "model": notice["dataset"]["model"], "metadata_url": notice["dataset"]["metadata_url"],
                        "topic": topic, "notification": notice["message"], **transfer, "grib": grib}
            # Use a same-directory temporary provenance file and atomically replace
            # both outputs. The database is committed only after both are present.
            fd, metadata_name = tempfile.mkstemp(prefix=".provenance-", suffix=".part", dir=model_dir)
            try:
                with os.fdopen(fd, "w", encoding="utf-8") as stream:
                    json.dump(manifest, stream, ensure_ascii=False, indent=2)
                    stream.write("\n")
                    stream.flush()
                    os.fsync(stream.fileno())
                os.replace(temporary, destination)
                os.replace(metadata_name, destination.with_suffix(".json"))
            finally:
                Path(metadata_name).unlink(missing_ok=True)
            self.db.execute("INSERT OR REPLACE INTO products VALUES (?, ?, ?)",
                            (notice["key"], str(destination.relative_to(self.output)), transfer["sha256"]))
            self.db.commit()
            self.stats["downloaded"] += 1
            emit("downloaded", **fields, path=str(destination), bytes=transfer["bytes"],
                 grib_messages=grib["message_count"], integrity_verified=transfer["integrity_verified"])
            return "downloaded"
        except NotForecast as exc:
            self.db.rollback()
            self.stats["filtered_products"] += 1
            emit("product_filtered", **fields, reason=str(exc))
            return "filtered"
        except (Rejected, DownloadError, OSError, sqlite3.Error) as exc:
            self.db.rollback()
            self.stats["failed"] += 1
            reason = str(exc) if isinstance(exc, (Rejected, DownloadError)) else type(exc).__name__
            emit("download_failed", **fields, reason=reason)
            return "failed"
        finally:
            if temporary:
                temporary.unlink(missing_ok=True)


def configure_proxy(client, enabled: bool) -> None:
    if not enabled:
        return
    value = os.environ.get("HTTPS_PROXY") or os.environ.get("https_proxy")
    if not value:
        raise ValueError("--proxy-env requires HTTPS_PROXY")
    parsed = urlsplit(value)
    if parsed.scheme != "http" or not parsed.hostname:
        raise ValueError("MQTT proxy support requires an HTTP CONNECT proxy URL")
    try:
        import socks
    except ImportError as exc:
        raise ValueError("--proxy-env requires PySocks") from exc
    client.proxy_set(proxy_type=socks.HTTP, proxy_addr=parsed.hostname,
                     proxy_port=parsed.port or 80, proxy_username=unquote(parsed.username) if parsed.username else None,
                     proxy_password=unquote(parsed.password) if parsed.password else None, proxy_rdns=True)


def make_mqtt_client(broker_id: str, broker: dict, topics: list[str], messages: queue.Queue,
                     network_stats: dict, stats_lock: threading.Lock, *, proxy_env: bool = False):
    import paho.mqtt.client as mqtt
    client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2,
                         client_id="weather-source-" + uuid.uuid4().hex[:20],
                         protocol=mqtt.MQTTv311, transport=broker.get("transport", "tcp"))
    if broker.get("username"):
        password = os.environ.get(broker["password_env"], "") if broker.get("password_env") else broker.get("password")
        client.username_pw_set(broker["username"], password)
    client.tls_set(cert_reqs=ssl.CERT_REQUIRED)
    client.reconnect_delay_set(min_delay=1, max_delay=30)
    if broker.get("transport") == "websockets":
        client.ws_set_options(path=broker.get("websocket_path", "/mqtt"))
    configure_proxy(client, proxy_env)

    def on_connect(client, userdata, flags, reason_code, properties):
        if reason_code != 0:
            emit("connect_failed", broker=broker_id, reason=str(reason_code))
            return
        with stats_lock:
            network_stats["connected"].add(broker_id)
        emit("connected", broker=broker_id)
        client.subscribe([(topic + "/#", 1) for topic in topics])

    def on_subscribe(client, userdata, mid, reason_codes, properties):
        if reason_codes and all(not code.is_failure for code in reason_codes):
            with stats_lock:
                network_stats["subscribed"].add(broker_id)
            emit("subscribed", broker=broker_id, topics=len(reason_codes))
        else:
            emit("subscribe_failed", broker=broker_id)

    def on_disconnect(client, userdata, disconnect_flags, reason_code, properties):
        emit("disconnected", broker=broker_id, reason=str(reason_code))

    def on_connect_fail(client, userdata):
        emit("connect_failed", broker=broker_id, reason="network connection attempt failed")

    def on_message(client, userdata, message):
        if len(message.payload) > MAX_WNM_BYTES:
            with stats_lock:
                network_stats["oversized"] += 1
            return
        try:
            messages.put_nowait((message.topic, bytes(message.payload), broker_id))
        except queue.Full:
            with stats_lock:
                network_stats["queue_dropped"] += 1

    client.on_connect, client.on_subscribe = on_connect, on_subscribe
    client.on_disconnect, client.on_message = on_disconnect, on_message
    client.on_connect_fail = on_connect_fail
    return client


def stopped(receiver: Receiver, args, deadline: float | None) -> bool:
    return ((deadline is not None and time.monotonic() >= deadline)
            or (args.max_messages > 0 and receiver.stats["received"] >= args.max_messages)
            or (args.max_downloads > 0 and receiver.stats["downloaded"] >= args.max_downloads))


def listen(receiver: Receiver, args) -> dict:
    broker_ids = args.broker or receiver.config["default_brokers"]
    if not set(broker_ids) <= set(receiver.config["brokers"]):
        raise ValueError("unknown broker id; run list")
    network = {"connected": set(), "subscribed": set(), "queue_dropped": 0, "oversized": 0}
    messages, lock, clients = queue.Queue(maxsize=args.queue_size), threading.Lock(), []
    topics = sorted({t for d in receiver.datasets for t in dataset_topics(d, args.channel)})
    capture = None
    try:
        if args.capture:
            args.capture.parent.mkdir(parents=True, exist_ok=True)
            capture = args.capture.open("a", encoding="utf-8")
        for broker_id in broker_ids:
            broker = receiver.config["brokers"][broker_id]
            client = make_mqtt_client(broker_id, broker, topics, messages, network, lock, proxy_env=args.proxy_env)
            clients.append(client)
            client.connect_async(broker["host"], broker["port"], keepalive=30)
            client.loop_start()
        while not stopped(receiver, args, receiver.deadline):
            try:
                topic, payload, broker_id = messages.get(timeout=.2)
            except queue.Empty:
                continue
            if capture:
                try:
                    data = json.loads(payload)
                    capture.write(json.dumps({"topic": topic, "payload": data, "broker": broker_id}, ensure_ascii=False) + "\n")
                    capture.flush()
                except (ValueError, UnicodeError, RecursionError):
                    pass
            receiver.handle(topic, payload, broker_id)
    except KeyboardInterrupt:
        emit("stopping", reason="keyboard interrupt")
    finally:
        for client in clients:
            client.disconnect()
            client.loop_stop()
        if capture:
            capture.close()
    return {key: sorted(value) if isinstance(value, set) else value for key, value in network.items()}


def replay(receiver: Receiver, args) -> None:
    with args.input.open("rb") as stream:
        maximum = MAX_WNM_BYTES + 2048
        for line in iter(lambda: stream.readline(maximum + 1), b""):
            if stopped(receiver, args, receiver.deadline):
                break
            if len(line) > maximum:
                while line and not line.endswith(b"\n"):
                    line = stream.readline(maximum + 1)
                receiver.stats["received"] += 1
                receiver.stats["rejected"] += 1
                emit("rejected", reason="oversized replay envelope")
                continue
            try:
                envelope = json.loads(line)
                if not isinstance(envelope, dict) or "topic" not in envelope or "payload" not in envelope:
                    raise ValueError("invalid envelope")
            except (ValueError, UnicodeError, RecursionError):
                receiver.stats["received"] += 1
                receiver.stats["rejected"] += 1
                emit("rejected", reason="invalid replay envelope")
                continue
            receiver.handle(envelope["topic"], envelope["payload"], "replay")


def recent(receiver: Receiver, args) -> None:
    """Fetch a bounded recent window; this is not an exhaustive archive crawl."""
    import requests
    for dataset in receiver.datasets:
        if dataset.get("status", "").startswith("legacy") or stopped(receiver, args, receiver.deadline):
            continue
        query = urlencode({"f": "json", "metadata_id": dataset["metadata_id"],
                           "limit": args.limit, "sortby": "-pubtime"})
        try:
            timeout = args.timeout if receiver.deadline is None else min(args.timeout, max(.1, receiver.deadline - time.monotonic()))
            with requests.get(RECENT_ENDPOINT + "?" + query, stream=True, allow_redirects=False,
                              timeout=(min(5, timeout), timeout)) as response:
                if response.status_code != 200:
                    raise DownloadError(f"Replay API HTTP status {response.status_code}")
                body = bytearray()
                for chunk in response.iter_content(65536):
                    if receiver.deadline is not None and time.monotonic() >= receiver.deadline:
                        raise DownloadError("Replay API deadline reached")
                    body.extend(chunk)
                    if len(body) > 2 * 1024**2:
                        raise DownloadError("Replay API response exceeds 2 MiB")
                collection = json.loads(body)
            if not isinstance(collection, dict) or not isinstance(collection.get("features"), list):
                raise DownloadError("Replay API returned no FeatureCollection")
            for message in collection["features"][:args.limit]:
                if stopped(receiver, args, receiver.deadline):
                    break
                props = message.get("properties", {}) if isinstance(message, dict) else {}
                if not isinstance(props, dict):
                    props = {}
                # Do not trust the server-side query filter on its own.
                if props.get("metadata_id") != dataset["metadata_id"]:
                    receiver.stats["received"] += 1
                    receiver.stats["rejected"] += 1
                    emit("rejected", reason="Replay API metadata_id mismatch")
                    continue
                receiver.handle(props.get("topic", ""), message, "canada-replay")
        except (requests.RequestException, DownloadError, ValueError, RecursionError) as exc:
            receiver.stats["failed"] += 1
            reason = str(exc) if isinstance(exc, DownloadError) else type(exc).__name__
            emit("recent_failed", model=dataset["model"], reason=reason)


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=["list", "validate-config", "listen", "replay", "recent"])
    parser.add_argument("--config", type=Path, default=DEFAULT_CONFIG)
    parser.add_argument("--models", help="comma-separated model ids, or all; default: domestic PLAV models")
    parser.add_argument("--broker", action="append", help="configured broker id; repeat for multiple brokers")
    parser.add_argument("--channel", choices=["cache", "origin", "both"], default="both")
    parser.add_argument("--output", type=Path, default=Path("wis2-output"))
    parser.add_argument("--inspect", "--no-download", action="store_true", help="validate and report notifications only")
    parser.add_argument("--duration", type=float, default=0, help="stop after this many seconds; 0 means continuous")
    parser.add_argument("--max-messages", type=int, default=0, help="stop after this many received messages; 0 means no limit")
    parser.add_argument("--max-downloads", type=int, default=0, help="stop after this many successful downloads; 0 means no limit")
    parser.add_argument("--max-bytes", type=int, default=64 * 1024**2)
    parser.add_argument("--timeout", type=float, default=30)
    parser.add_argument("--retries", type=int, default=2)
    parser.add_argument("--queue-size", type=int, default=256)
    parser.add_argument("--proxy-env", action="store_true", help="use HTTPS_PROXY HTTP CONNECT routing for MQTT (PySocks required)")
    parser.add_argument("--input", type=Path, help="replay JSONL containing {topic,payload}")
    parser.add_argument("--capture", type=Path, help="append received JSON notifications for later replay")
    parser.add_argument("--limit", type=int, default=3, help="recent: records per current dataset, 1..100")
    args = parser.parse_args(argv)
    if (not math.isfinite(args.duration) or not math.isfinite(args.timeout)
            or min(args.duration, args.max_messages, args.max_downloads, args.retries) < 0
            or min(args.max_bytes, args.timeout, args.queue_size) <= 0 or not 1 <= args.limit <= 100):
        parser.error("limits must be positive; duration/message/download/retry limits may be zero")
    if args.command == "replay" and args.input is None:
        parser.error("replay requires --input")
    receiver = None
    try:
        config = load_config(args.config)
        datasets = selected_datasets(config, args.models)
        if args.command in {"list", "validate-config"}:
            emit("configuration", models=config["models"], default_models=config["default_models"],
                 brokers={key: {"host": value["host"], "port": value["port"], "transport": value.get("transport", "tcp")}
                          for key, value in config["brokers"].items()},
                 datasets=[{"model": d["model"], "metadata_id": d["metadata_id"], "topic": d["topic"]} for d in datasets])
            return 0
        deadline = time.monotonic() + args.duration if args.duration else None
        receiver = Receiver(config, datasets, args.output, inspect=args.inspect, channel=args.channel,
                            max_bytes=args.max_bytes, timeout=args.timeout, retries=args.retries, deadline=deadline)
        network = listen(receiver, args) if args.command == "listen" else None
        if args.command == "replay":
            replay(receiver, args)
        elif args.command == "recent":
            recent(receiver, args)
        emit("summary", **receiver.stats, network=network,
             note="No forecast product was downloaded." if not receiver.stats["downloaded"] else "Forecast GRIB validation completed.")
        if receiver.stats["failed"] or (network is not None and (not network["subscribed"] or network["queue_dropped"] or network["oversized"])):
            return 1
        return 0
    except (ValueError, KeyError, TypeError, OSError, DownloadError, ImportError) as exc:
        reason = str(exc) if isinstance(exc, (ValueError, DownloadError)) else type(exc).__name__
        emit("error", reason=reason)
        return 2
    finally:
        if receiver is not None:
            receiver.close()


if __name__ == "__main__":
    raise SystemExit(main())
