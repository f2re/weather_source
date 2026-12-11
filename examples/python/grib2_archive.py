#!/usr/bin/env python3
"""Bounded GRIB2 archive planner, downloader and WIS2 discovery (stdlib only)."""
from __future__ import annotations
import argparse
import bz2
import gzip
import hashlib
import json
import re
import sys
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from urllib.parse import urlencode, urljoin, urlsplit
from urllib.request import Request, urlopen
from urllib.error import HTTPError

ROOT = Path(__file__).resolve().parents[2]
REGISTRY = ROOT / "catalog/grib2-access.json"
CHUNK = 1024 * 1024

def registry():
    return {s["id"]: s for s in json.loads(REGISTRY.read_text(encoding="utf-8"))["sources"]}

def integers(raw):
    result = sorted(set(int(x) for x in raw.split(",")))
    if not result or min(result) < 0:
        raise ValueError("expected comma-separated nonnegative integers")
    return result

def days(start, end):
    if start > end or (end - start).days > 3660:
        raise ValueError("invalid range or more than 3661 days")
    for i in range((end - start).days + 1):
        yield start + timedelta(days=i)

def make_plan(source, start, end, cycles, leads, basis="init", options=None, max_files=500):
    if source["method"] != "template":
        raise ValueError("source requires actual catalogue/API links; see registry and guide")
    options = options or {}
    if not set(options) <= set(source.get("options", {})):
        raise ValueError("unsupported option")
    values = {**source.get("defaults", {}), **options}
    for key, value in values.items():
        if value not in source["options"][key]:
            raise ValueError(f"invalid {key}: {value}")
    if source["id"] == "ecmwf-aws-forecast-archive" and (values["stream"], values["product"]) not in {("oper","fc"),("scda","fc"),("enfo","ef"),("enfo","ep")}:
        raise ValueError("incompatible ECMWF stream/product")
    if not cycles or not leads or not set(cycles) <= set(source["cycles"]) or min(leads) < 0 or max(leads) > source["lead_max"]:
        raise ValueError("unsupported cycle or lead")
    if max_files < 1 or basis not in ("init", "valid"):
        raise ValueError("invalid file limit or basis")
    first = start - timedelta(days=(max(leads)+23)//24) if basis == "valid" else start
    if start > end:
        raise ValueError("start after end")
    result = []
    for day in days(first, end):
        if source.get("start") and day < date.fromisoformat(source["start"]):
            continue
        if source.get("end") and day > date.fromisoformat(source["end"]):
            continue
        for cycle in cycles:
            init = datetime(day.year, day.month, day.day, cycle, tzinfo=timezone.utc)
            for lead in leads:
                valid = init + timedelta(hours=lead)
                if basis == "valid" and not start <= valid.date() <= end:
                    continue
                fields = dict(ymd=day.strftime("%Y%m%d"), day=day.isoformat(), hh=f"{cycle:02d}", lead=lead, fff=f"{lead:03d}", ff=f"{lead:02d}", **values)
                if "variable" in values:
                    fields.update(var_upper=values["variable"].upper(), var_lower=values["variable"].lower())
                urls = [urljoin(source["url"], t.format(**fields)) for t in source["templates"]]
                result.append(dict(source=source["id"], init=init.isoformat(), valid=valid.isoformat(), lead_h=lead, options=values.copy(), urls=urls))
                if len(result) > max_files:
                    raise ValueError("plan exceeds --max-files; narrow request")
    if not result:
        raise ValueError("no candidate files in requested range")
    return result

def open_https(url):
    if urlsplit(url).scheme != "https" or not urlsplit(url).hostname:
        raise ValueError("HTTPS URL required")
    response = urlopen(Request(url, headers={"User-Agent":"weather-source-grib2/1.0","Accept-Encoding":"identity"}), timeout=60)
    if urlsplit(response.geturl()).scheme != "https":
        response.close()
        raise ValueError("non-HTTPS redirect")
    return response

def probe(url):
    """HEAD only. A 403/405 or no length is inconclusive, not absence."""
    if urlsplit(url).scheme != "https" or not urlsplit(url).hostname:
        raise ValueError("HTTPS URL required")
    try:
        with urlopen(Request(url, method="HEAD", headers={"User-Agent":"weather-source-grib2/1.0","Accept-Encoding":"identity"}), timeout=30) as response:
            return int(response.headers["Content-Length"]) if response.headers.get("Content-Length") else None
    except HTTPError as exc:
        if exc.code in (404,410):
            raise
        if exc.code in (403,405):
            return None
        raise

def validate_grib2(path, max_unpacked=20*1024**3):
    """Check every message envelope and trailer, including compressed payloads."""
    with path.open("rb") as raw:
        magic = raw.read(3)
    opener = bz2.open if magic == b"BZh" else gzip.open if magic[:2] == b"\x1f\x8b" else open
    total = count = 0
    with opener(path, "rb") as stream:
        while True:
            head = stream.read(16)
            if not head:
                break
            if len(head) != 16 or head[:4] != b"GRIB" or head[7] != 2:
                raise ValueError("not a pure GRIB edition 2 stream")
            size = int.from_bytes(head[8:16], "big")
            if size < 20 or total + size > max_unpacked:
                raise ValueError("invalid message size or unpacked size limit")
            remaining = size - 20
            while remaining:
                chunk = stream.read(min(CHUNK,remaining))
                if not chunk:
                    raise ValueError("truncated GRIB message")
                remaining -= len(chunk)
            if stream.read(4) != b"7777":
                raise ValueError("missing GRIB end section")
            total += size
            count += 1
    if not count:
        raise ValueError("empty GRIB stream")
    return count

def filename(url):
    name = urlsplit(url).path.rsplit("/",1)[-1]
    if not name or name in (".","..") or not re.fullmatch(r"[A-Za-z0-9_.-]+",name):
        raise ValueError("unsafe or missing URL filename")
    return name

def download(url, target, budget, max_unpacked):
    if target.exists():
        raise FileExistsError(f"will not overwrite {target}")
    size = probe(url)
    if size is not None and size > budget[0]:
        raise ValueError("object exceeds remaining byte budget")
    target.parent.mkdir(parents=True,exist_ok=True)
    temp = target.with_name(target.name+".part")
    digest = hashlib.sha256()
    received = 0
    with temp.open("xb") as output:
        try:
            with open_https(url) as response:
                if response.status != 200:
                    raise ValueError(f"expected complete HTTP 200, got {response.status}")
                expected = response.headers.get("Content-Length")
                while True:
                    block = response.read(min(CHUNK,max(1,budget[0]+1)))
                    if not block:
                        break
                    budget[0] -= len(block)
                    if budget[0] < 0:
                        raise ValueError("download budget exhausted")
                    received += len(block)
                    digest.update(block)
                    output.write(block)
                if expected is not None and received != int(expected):
                    raise ValueError("Content-Length mismatch")
            output.flush()
            messages = validate_grib2(temp,max_unpacked)
        except BaseException:
            output.close()
            temp.unlink(missing_ok=True)
            raise
    if target.exists():
        temp.unlink(missing_ok=True)
        raise FileExistsError(target)
    temp.rename(target)
    return {"url":url,"path":str(target),"bytes":received,"sha256":digest.hexdigest(),"messages":messages,"status":"downloaded_structurally_valid"}

def discover(query, pages, root):
    """Return raw WCMP2 records, following same-host pagination; not data download."""
    if pages < 1 or pages > 50:
        raise ValueError("--pages must be 1..50")
    endpoint = root.rstrip("/") + "/collections/wis2-discovery-metadata/items"
    url = endpoint+"?"+urlencode({"q":query,"f":"json","limit":100})
    seen = set()
    for _ in range(pages):
        if url in seen or urlsplit(url).netloc != urlsplit(endpoint).netloc:
            raise ValueError("unexpected pagination URL")
        seen.add(url)
        with open_https(url) as response:
            body = response.read(20*CHUNK+1)
        if len(body)>20*CHUNK:
            raise ValueError("metadata response too large")
        obj = json.loads(body)
        for item in obj.get("features",[]):
            print(json.dumps(item,ensure_ascii=False))
        nxt = next((link["href"] for link in obj.get("links",[]) if link.get("rel")=="next" and link.get("href")),None)
        if not nxt:
            return
        url = urljoin(url,nxt)
    print("page limit reached; search may be incomplete",file=sys.stderr)


def object_listing(root, prefix, pages):
    """Anonymous S3 ListObjectsV2; no payload downloads."""
    from xml.etree import ElementTree
    from urllib.parse import quote
    if not prefix or prefix.startswith("/") or not 1 <= pages <= 50:
        raise ValueError("nonempty prefix and 1..50 pages required")
    token = None
    for _ in range(pages):
        params = {"list-type":"2","prefix":prefix,"max-keys":1000}
        if token:
            params["continuation-token"] = token
        with open_https(root.rstrip("/")+"/?"+urlencode(params)) as response:
            data = response.read(20*CHUNK+1)
        if len(data)>20*CHUNK:
            raise ValueError("object listing exceeds limit")
        doc = ElementTree.fromstring(data)
        for node in doc.findall("{*}Contents"):
            key=node.findtext("{*}Key")
            if key is None or not key.startswith(prefix):
                raise ValueError("unexpected S3 key")
            yield {"key":key,"bytes":int(node.findtext("{*}Size")),"modified":node.findtext("{*}LastModified"),"url":root.rstrip("/")+"/"+quote(key,safe="/")}
        if doc.findtext("{*}IsTruncated")!="true":
            return
        nxt=doc.findtext("{*}NextContinuationToken")
        if not nxt or nxt==token:
            raise ValueError("invalid S3 continuation")
        token=nxt
    print("page limit reached; listing may be incomplete",file=sys.stderr)

def html_links(url, contains):
    """List actual HTTPS hrefs; no recursive crawling or auth bypass."""
    from html.parser import HTMLParser
    class Parser(HTMLParser):
        def __init__(self):
            super().__init__()
            self.links=set()
        def handle_starttag(self,tag,attrs):
            if tag=="a":
                href=dict(attrs).get("href")
                if href:
                    self.links.add(href)
    with open_https(url) as response:
        base=response.geturl()
        raw=response.read(20*CHUNK+1)
    if len(raw)>20*CHUNK:
        raise ValueError("HTML listing exceeds limit")
    p=Parser()
    p.feed(raw.decode("utf-8",errors="replace"))
    for href in sorted(p.links):
        link=urljoin(base,href)
        if urlsplit(link).scheme=="https" and contains.lower() in link.lower():
            yield {"url":link,"same_host":urlsplit(link).netloc==urlsplit(base).netloc}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command",required=True)
    sub.add_parser("list")
    for cmd in ("plan","fetch"):
        p = sub.add_parser(cmd)
        p.add_argument("--source",required=True)
        p.add_argument("--start",required=True,type=date.fromisoformat)
        p.add_argument("--end",required=True,type=date.fromisoformat)
        p.add_argument("--cycles",required=True,type=integers)
        p.add_argument("--leads",required=True,type=integers)
        p.add_argument("--basis",choices=["init","valid"],default="init")
        p.add_argument("--option",action="append",default=[],help="source option key=value")
        p.add_argument("--max-files",type=int,default=500)
        if cmd=="fetch":
            p.add_argument("--out",type=Path,default=Path("weather_data"))
            p.add_argument("--max-gib",type=float,default=5)
            p.add_argument("--max-unpacked-gib",type=float,default=20)
    p = sub.add_parser("download-url")
    p.add_argument("--url",required=True)
    p.add_argument("--out",type=Path,default=Path("weather_data"))
    p.add_argument("--max-gib",type=float,default=5)
    p.add_argument("--max-unpacked-gib",type=float,default=20)
    p = sub.add_parser("objects", help="anonymous S3 ListObjectsV2")
    p.add_argument("--source",required=True)
    p.add_argument("--prefix",required=True)
    p.add_argument("--pages",type=int,default=3)
    p = sub.add_parser("links", help="actual HTML catalogue hrefs")
    p.add_argument("--url",required=True)
    p.add_argument("--contains",required=True)
    p = sub.add_parser("discover")
    p.add_argument("--query",required=True)
    p.add_argument("--pages",type=int,default=3)
    p.add_argument("--root",choices=registry()["wmo-wis2"]["gdc_roots"],default=registry()["wmo-wis2"]["gdc_roots"][0])
    a = parser.parse_args()
    try:
        if a.command=="list":
            print(json.dumps(list(registry().values()),ensure_ascii=False,indent=2)); return 0
        if a.command=="objects":
            source=registry()[a.source]
            root=source.get("object_root",source["url"])
            if ".s3." not in urlsplit(root).hostname:
                raise ValueError("source is not an S3 bucket root")
            for row in object_listing(root,a.prefix,a.pages):
                print(json.dumps(row,ensure_ascii=False))
            return 0
        if a.command=="links":
            for row in html_links(a.url,a.contains):
                print(json.dumps(row,ensure_ascii=False))
            return 0
        if a.command=="discover":
            discover(a.query,a.pages,a.root); return 0
        if a.command=="download-url":
            jobs=[{"source":"explicit-url","urls":[a.url]}]
        else:
            jobs=make_plan(registry()[a.source],a.start,a.end,a.cycles,a.leads,a.basis,dict(x.split("=",1) for x in a.option),a.max_files)
        if a.command=="plan":
            print(json.dumps(jobs,ensure_ascii=False,indent=2)); return 0
        budget=[int(a.max_gib*1024**3)]
        unpacked=int(a.max_unpacked_gib*1024**3)
        if budget[0]<=0 or unpacked<=0:
            raise ValueError("positive byte limits required")
        a.out.mkdir(parents=True,exist_ok=True)
        failed=0
        with (a.out/"manifest.jsonl").open("a",encoding="utf-8") as manifest:
            for job in jobs:
                errors=[]
                for url in job["urls"]:
                    try:
                        folder=a.out/job["source"]
                        if "init" in job:
                            folder=folder/job["init"][:10]/job["init"][11:13]
                        row=download(url,folder/filename(url),budget,unpacked)
                        break
                    except Exception as exc:
                        errors.append({"url":url,"error":str(exc)})
                else:
                    row={"status":"failed","errors":errors}; failed+=1
                record={**job,**row}
                manifest.write(json.dumps(record,ensure_ascii=False)+"\n"); manifest.flush()
                print(json.dumps(record,ensure_ascii=False))
        return 1 if failed else 0
    except Exception as exc:
        print(str(exc),file=sys.stderr); return 2

if __name__=="__main__":
    raise SystemExit(main())
