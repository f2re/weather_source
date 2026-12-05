"""Receiver risks: exact attribution, WNM versions, HTTP bounds, GRIB and retries.

The three public notification fixtures were obtained from the Canadian WIS2
Replay API on 2026-12-05. Tests do not contact their URLs. GRIB samples used here
are generated locally; the live payload checks are recorded separately.
"""
from __future__ import annotations

import base64
import copy
import hashlib
import importlib.util
import json
from pathlib import Path
import queue
import socket
import sys
import threading
import types

import pytest

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("wis2_russian_models", ROOT / "examples/python/wis2_russian_models.py")
receiver = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(receiver)


@pytest.fixture
def config():
    return receiver.load_config(receiver.DEFAULT_CONFIG)


@pytest.fixture
def notifications():
    return [json.loads(line) for line in (ROOT / "tests/fixtures/wis2_russian_models.jsonl").read_text().splitlines()]


def notice(config, envelope):
    return receiver.parse_notification(envelope["topic"], envelope["payload"],
                                       receiver.selected_datasets(config, "all"), config["download"])


def test_real_notifications_and_domestic_default(config, notifications):
    assert [notice(config, item)["dataset"]["model"] for item in notifications] == ["plav", "enslav", "icon-ru"]
    domestic = receiver.selected_datasets(config, None)
    assert {d["model"] for d in domestic} == {"plav", "enslav"}
    with pytest.raises(receiver.Rejected, match="allowlist"):
        receiver.parse_notification(notifications[2]["topic"], notifications[2]["payload"], domestic, config["download"])


@pytest.mark.parametrize("mutation", [
    lambda e: e["payload"]["properties"].update(metadata_id="urn:wmo:md:de-dwd:icon"),
    lambda e: e.update(topic=e["topic"].replace("ru-roshydromet-wmc", "ru-roshydromet-wmc-spoof")),
    lambda e: e.update(topic=e["topic"].replace("/prediction/forecast/", "/observations/")),
    lambda e: e["payload"]["properties"].pop("metadata_id"),
    lambda e: e["payload"].update(id="not-a-uuid"),
    lambda e: e["payload"].update(conformsTo=["unknown"]),
    lambda e: e["payload"].update(version="v04"),
    lambda e: e["payload"].update(geometry={"type":"Point","coordinates":[float("nan"),0]}),
    lambda e: e["payload"]["properties"].update(pubtime="2026-12-05T12:00:00"),
    lambda e: e["payload"]["links"][0].update(type="image/png"),
    lambda e: e["payload"]["links"][0].update(rel="about"),
])
def test_reject_foreign_observations_and_malformed_wnm(config, notifications, mutation):
    item = copy.deepcopy(notifications[0])
    mutation(item)
    with pytest.raises(receiver.Rejected):
        notice(config, item)


def test_legacy_version_and_update_link(config, notifications):
    item = copy.deepcopy(notifications[0])
    item["payload"].pop("conformsTo")
    item["payload"]["version"] = "v04"
    item["payload"]["links"][0]["rel"] = "update"
    assert notice(config, item)["link"]["rel"] == "update"


def test_child_topics_are_boundary_aware(config, notifications):
    item = copy.deepcopy(notifications[0])
    item["topic"] += "/temperature"
    item["payload"]["properties"]["topic"] = item["topic"]
    assert notice(config, item)["dataset"]["model"] == "plav"
    item["topic"] = notifications[0]["topic"] + "foreign"
    item["payload"]["properties"]["topic"] = item["topic"]
    with pytest.raises(receiver.Rejected):
        notice(config, item)


def test_wnm_size_bound(config, notifications):
    item = copy.deepcopy(notifications[0])
    item["payload"]["large"] = "x" * 8192
    with pytest.raises(receiver.Rejected, match="8192"):
        notice(config, item)


@pytest.mark.parametrize("raw", [b"[" * 3000 + b"]" * 3000,
                                   b'{"type":"Feature","type":"Other"}',
                                   b'{"value":NaN}'])
def test_adversarial_json_is_rejected_without_crashing(config, notifications, raw):
    with pytest.raises(receiver.Rejected):
        receiver.parse_notification(notifications[0]["topic"], raw, config["datasets"], config["download"])


@pytest.mark.parametrize("url", [
    "file:///etc/passwd", "http://127.0.0.1/data/a", "http://localhost/data/a",
    "http://wis2box.mecom.ru.evil.example/data/a", "http://user:password@wis2box.mecom.ru/data/a",
    "http://wis2box.mecom.ru/admin/a", "http://wis2box.mecom.ru/data/../admin/a",
    "http://wis2box.mecom.ru/data/%2e%2e/admin/a", "http://wis2box.mecom.ru:22/data/a",
])
def test_download_url_restrictions(config, url):
    with pytest.raises(receiver.Rejected):
        receiver.validate_download_url(url, config["download"])


def test_private_dns_rejected(config, monkeypatch):
    monkeypatch.setattr(socket, "getaddrinfo", lambda *a, **k: [(None,None,None,None,("10.0.0.1",80))])
    with pytest.raises(receiver.Rejected, match="non-public"):
        receiver.validate_download_url("http://wis2box.mecom.ru/data/a", config["download"], resolve=True)


def test_proxy_dns_does_not_require_local_resolution(config, monkeypatch):
    monkeypatch.setenv("HTTP_PROXY", "http://proxy.example:3128")
    def unavailable(*a, **k):
        raise socket.gaierror("unavailable")
    monkeypatch.setattr(socket, "getaddrinfo", unavailable)
    assert receiver.validate_download_url("http://wis2box.mecom.ru/data/a", config["download"], resolve=True) == "wis2box.mecom.ru"


def test_http_requires_base64_integrity(config, notifications):
    item = copy.deepcopy(notifications[0])
    item["payload"]["properties"].pop("integrity")
    with pytest.raises(receiver.Rejected, match="checksum"):
        notice(config, item)
    item["payload"]["properties"]["integrity"] = {"method":"sha512","value":"00" * 64}
    with pytest.raises(receiver.Rejected):
        notice(config, item)


def synthetic_grib():
    return b"GRIB" + b"\0\0\0\2" + (20).to_bytes(8,"big") + b"7777"


def test_grib_framing_and_gts_wrapper(tmp_path):
    path = tmp_path / "product"
    frame = synthetic_grib()
    path.write_bytes(frame + frame)
    assert receiver.grib_frames(path) == [(0,20),(20,20)]
    header = b"\x01\r\r\n700\r\r\nYIRV98 RUWC 050000\r\r\n"
    path.write_bytes(header + frame + b"\r\r\n\x03")
    assert receiver.grib_frames(path) == [(len(header),20)]
    for invalid in (b"",frame[:-1],frame+b"junk",b"untrusted"+frame,header+frame+b"bad!"):
        path.write_bytes(invalid)
        with pytest.raises(receiver.Rejected):
            receiver.grib_frames(path)


class Response:
    def __init__(self, body=b"", status=200, headers=None):
        self.body, self.status_code = body, status
        self.headers = {"Content-Length":str(len(body)), **(headers or {})}
    def __enter__(self): return self
    def __exit__(self, *args): pass
    def close(self): pass
    def iter_content(self, chunk_size=None):
        yield self.body


def mock_http(monkeypatch, responses):
    import requests
    calls=[]
    class Session:
        def __enter__(self): return self
        def __exit__(self,*a): pass
        def get(self,url,**kwargs):
            calls.append((url,kwargs))
            return responses.pop(0)
    monkeypatch.setattr(requests,"Session",Session)
    monkeypatch.setattr(socket,"getaddrinfo",lambda *a,**k:[(None,None,None,None,("93.184.216.34",80))])
    monkeypatch.setattr(receiver.time,"sleep",lambda seconds:None)
    return calls


def notification_for_body(config, notifications, body):
    item=copy.deepcopy(notifications[0])
    item["payload"]["links"][0]["length"]=len(body)
    item["payload"]["properties"]["integrity"]={"method":"sha512","value":base64.b64encode(hashlib.sha512(body).digest()).decode()}
    return notice(config,item)


def test_bounded_download_and_checksum(config, notifications, tmp_path, monkeypatch):
    body=synthetic_grib()
    n=notification_for_body(config,notifications,body)
    calls=mock_http(monkeypatch,[Response(body)])
    result=receiver.download_product(n,tmp_path/"part",config["download"],max_bytes=100)
    assert result["bytes"]==20 and result["integrity_verified"]
    assert calls[0][1]["allow_redirects"] is False
    mock_http(monkeypatch,[Response(body[:-1]+b"8")])
    with pytest.raises(receiver.Rejected,match="checksum"):
        receiver.download_product(n,tmp_path/"part",config["download"],max_bytes=100)
    assert not (tmp_path/"part").exists()


def test_download_size_and_redirect_are_revalidated(config, notifications, tmp_path, monkeypatch):
    n=notification_for_body(config,notifications,synthetic_grib())
    calls=mock_http(monkeypatch,[Response(status=302,headers={"Location":"http://127.0.0.1/data/a"})])
    with pytest.raises(receiver.Rejected):
        receiver.download_product(n,tmp_path/"part",config["download"],max_bytes=100)
    assert len(calls)==1
    mock_http(monkeypatch,[Response(b"x"*101)])
    with pytest.raises(receiver.Rejected,match="bound"):
        receiver.download_product(n,tmp_path/"part",config["download"],max_bytes=100)
    mock_http(monkeypatch,[Response(b"x"*101,headers={"Content-Length":"1"})])
    with pytest.raises(receiver.Rejected,match="bound"):
        receiver.download_product(n,tmp_path/"part",config["download"],max_bytes=100)


def test_download_network_failure_retries(config, notifications, tmp_path, monkeypatch):
    body=synthetic_grib();n=notification_for_body(config,notifications,body)
    calls=mock_http(monkeypatch,[Response(status=503),Response(body)])
    assert receiver.download_product(n,tmp_path/"part",config["download"],max_bytes=100,retries=1)["bytes"]==20
    assert len(calls)==2


def test_dedup_corrections_failure_retry_and_safe_names(config, notifications, tmp_path, monkeypatch):
    monkeypatch.setitem(sys.modules,"eccodes",types.SimpleNamespace())
    monkeypatch.setattr(receiver,"validate_grib",lambda *a:{"message_count":1,"messages":[]})
    body=synthetic_grib();attempts=[]
    def download(n,path,*a,**kwargs):
        attempts.append(n["key"])
        if len(attempts)==1:
            raise receiver.DownloadError("temporary network failure")
        path.write_bytes(body)
        return {"bytes":len(body),"sha256":hashlib.sha256(body).hexdigest(),"integrity_verified":True}
    monkeypatch.setattr(receiver,"download_product",download)
    item=copy.deepcopy(notifications[0]);item["payload"]["properties"]["data_id"]="../../outside"
    r=receiver.Receiver(config,receiver.selected_datasets(config,"all"),tmp_path/"output")
    try:
        assert r.handle(item["topic"],item["payload"])=="failed"
        assert r.db.execute("SELECT count(*) FROM products").fetchone()[0]==0
        assert r.handle(item["topic"],item["payload"])=="downloaded"
        # Cache's notification UUID changes; same data revision is still a duplicate.
        item["payload"]["id"]="00000000-0000-4000-8000-000000000000"
        assert r.handle(item["topic"],item["payload"],"second-broker")=="duplicate"
        item["payload"]["properties"]["pubtime"]="2026-12-05T10:00:00Z"
        assert r.handle(item["topic"],item["payload"])=="downloaded"
        assert r.db.execute("SELECT count(*) FROM products").fetchone()[0]==2
        files=list((tmp_path/"output/plav").glob("*.grib"))
        assert len(files)==2 and all(len(p.stem)==64 for p in files)
        assert not (tmp_path/"outside").exists()
        # A missing local payload must not be treated as permanently received.
        files[-1].write_bytes(b"corrupted")
        matching=notice(config,item)["key"]
        target=tmp_path/"output/plav"/(matching+".grib")
        target.unlink()
        assert r.handle(item["topic"],item["payload"])=="downloaded"
    finally:
        r.close()


def make_grib(path, *, centre=4, process=4, step=3, accumulated=False):
    eccodes=pytest.importorskip("eccodes")
    handle=eccodes.codes_grib_new_from_samples("regular_ll_sfc_grib2")
    try:
        eccodes.codes_set(handle,"centre",centre)
        eccodes.codes_set(handle,"typeOfGeneratingProcess",process)
        if accumulated:
            eccodes.codes_set(handle,"stepType","accum")
            eccodes.codes_set(handle,"typeOfProcessedData",0)
            eccodes.codes_set(handle,"startStep",0)
        eccodes.codes_set(handle,"endStep",step)
        with path.open("wb") as stream:
            eccodes.codes_write(handle,stream)
    finally:
        eccodes.codes_release(handle)


def test_eccodes_rejects_foreign_analysis_and_zero_lead(config,tmp_path):
    dataset=config["datasets"][0];p=tmp_path/"sample"
    for centre,process,step in [(98,4,3),(4,0,3),(4,4,0)]:
        make_grib(p,centre=centre,process=process,step=step)
        with pytest.raises(receiver.Rejected):
            receiver.validate_grib(p,dataset)
    make_grib(p,centre=4,process=4,step=3)
    assert receiver.validate_grib(p,dataset)["message_count"]==1


def test_accumulation_with_analysis_label_and_gts_envelope_is_forecast(config,tmp_path):
    dataset=config["datasets"][2];p=tmp_path/"icon"
    make_grib(p,centre=4,process=2,step=63,accumulated=True)
    p.write_bytes(b"\x01\r\r\n700\r\r\nYIRV98 RUWC 050000\r\r\n"+p.read_bytes()+b"\r\r\n\x03")
    result=receiver.validate_grib(p,dataset)
    assert result["messages"][0]["step"]=="0-63"


def test_all_grib_messages_must_pass(config,tmp_path):
    first,second=tmp_path/"first",tmp_path/"second"
    make_grib(first,centre=4,process=4);make_grib(second,centre=98,process=4)
    first.write_bytes(first.read_bytes()+second.read_bytes())
    with pytest.raises(receiver.Rejected,match="Moscow"):
        receiver.validate_grib(first,config["datasets"][0])


def test_mqtt_v2_callbacks_and_bounded_queue(config,monkeypatch):
    mqtt=pytest.importorskip("paho.mqtt.client")
    messages=queue.Queue(maxsize=1)
    stats={"connected":set(),"subscribed":set(),"queue_dropped":0,"oversized":0}
    client=receiver.make_mqtt_client("france",config["brokers"]["france"],["cache/test"],messages,stats,threading.Lock())
    subscriptions=[]
    monkeypatch.setattr(client,"subscribe",lambda value:subscriptions.extend(value))
    client.on_connect(client,None,None,0,None)
    client.on_subscribe(client,None,1,[types.SimpleNamespace(is_failure=False)],None)
    assert stats["connected"]==stats["subscribed"]=={"france"}
    assert subscriptions==[("cache/test/#",1)]
    client.on_disconnect(client,None,None,0,None)
    message=types.SimpleNamespace(topic="cache/test",payload=b"{}")
    client.on_message(client,None,message);client.on_message(client,None,message)
    assert stats["queue_dropped"]==1
    message.payload=b"x"*8193;client.on_message(client,None,message)
    assert stats["oversized"]==1


def test_recent_filters_api_results_client_side(config,notifications,tmp_path,monkeypatch):
    import requests
    wrong=copy.deepcopy(notifications[0]["payload"])
    wrong["properties"]["metadata_id"]="urn:wmo:md:de-dwd:icon"
    body=json.dumps({"features":[wrong]}).encode()
    monkeypatch.setattr(requests,"get",lambda *a,**kw:Response(body))
    r=receiver.Receiver(config,[config["datasets"][0]],tmp_path,inspect=True)
    args=types.SimpleNamespace(limit=1,timeout=2,max_messages=0,max_downloads=0)
    receiver.recent(r,args)
    assert r.stats["rejected"]==1 and r.stats["accepted"]==0


def test_bad_config_cannot_escape_model_directory(config,tmp_path):
    config["models"]["../../outside"]={"name":"bad"}
    path=tmp_path/"bad.json";path.write_text(json.dumps(config))
    with pytest.raises(ValueError,match="directory"):
        receiver.load_config(path)


def test_replay_bounds_a_long_line_and_continues(config,notifications,tmp_path):
    path=tmp_path/"replay.jsonl"
    path.write_bytes(b"x"*30000+b"\n"+json.dumps(notifications[0]).encode()+b"\n")
    r=receiver.Receiver(config,config["datasets"],tmp_path/"output",inspect=True)
    args=types.SimpleNamespace(input=path,max_messages=0,max_downloads=0)
    receiver.replay(r,args)
    assert r.stats["rejected"]==1 and r.stats["accepted"]==1


def test_zero_lead_product_is_filtered_without_marking_downloaded(config,notifications,tmp_path,monkeypatch):
    monkeypatch.setitem(sys.modules,"eccodes",types.SimpleNamespace())
    def download(n,path,*a,**kwargs):
        path.write_bytes(b"payload")
        return {"bytes":7,"sha256":hashlib.sha256(b"payload").hexdigest(),"integrity_verified":True}
    def validate(*a):
        raise receiver.NotForecast("zero-lead initial/analysis fields are excluded")
    monkeypatch.setattr(receiver,"download_product",download)
    monkeypatch.setattr(receiver,"validate_grib",validate)
    r=receiver.Receiver(config,config["datasets"],tmp_path/"output")
    try:
        assert r.handle(notifications[0]["topic"],notifications[0]["payload"])=="filtered"
        assert r.stats["filtered_products"]==1 and r.stats["failed"]==0
        assert r.db.execute("SELECT count(*) FROM products").fetchone()[0]==0
        assert not list((tmp_path/"output").rglob("*.grib"))
    finally:
        r.close()


def malformed_wire_payloads(envelope):
    """Regressions from the independent audit, all below the WNM byte limit."""
    payloads=[b"["*1200+b"]"*1200]
    for mutate in (
        lambda message: message["properties"]["integrity"].update(method=[]),
        lambda message: message["links"][0].update(rel=[]),
        lambda message: message["properties"].update(data_id="bad"+chr(0xD800)),
        lambda message: message.update(geometry={"type":"Point","coordinates":[10**400,0]}),
    ):
        message=copy.deepcopy(envelope["payload"])
        mutate(message)
        # ensure_ascii preserves a lone surrogate as a JSON escape on the wire.
        payloads.append(json.dumps(message,ensure_ascii=True,separators=(",",":")).encode("ascii"))
    assert all(len(payload)<8192 for payload in payloads)
    return payloads


def test_listener_capture_survives_bad_wire_payloads_then_valid(config,notifications,tmp_path,monkeypatch):
    bad=malformed_wire_payloads(notifications[0])
    valid=json.dumps(notifications[0]["payload"]).encode()
    sequence=bad+[valid]
    def make_client(broker_id,broker,topics,messages,network_stats,stats_lock,**kwargs):
        class Client:
            def connect_async(self,*args,**kwargs):
                network_stats["connected"].add(broker_id)
            def loop_start(self):
                network_stats["subscribed"].add(broker_id)
                for payload in sequence:
                    messages.put_nowait((notifications[0]["topic"],payload,broker_id))
            def disconnect(self): pass
            def loop_stop(self): pass
        return Client()
    monkeypatch.setattr(receiver,"make_mqtt_client",make_client)
    capture=tmp_path/"capture.jsonl"
    args=types.SimpleNamespace(broker=["france"],channel="both",queue_size=16,capture=capture,
                               proxy_env=False,max_messages=len(sequence),max_downloads=0)
    r=receiver.Receiver(config,config["datasets"],tmp_path/"output",inspect=True,
                        deadline=receiver.time.monotonic()+3)
    network=receiver.listen(r,args)
    assert network["subscribed"]==["france"]
    assert r.stats["received"]==len(sequence)
    assert r.stats["rejected"]==len(bad) and r.stats["accepted"]==1
    captured=[json.loads(line) for line in capture.read_text().splitlines()]
    assert captured[-1]["payload"]["properties"]["data_id"]==notifications[0]["payload"]["properties"]["data_id"]


def test_unexpected_json_field_types_do_not_crash_receiver(config,notifications,tmp_path):
    r=receiver.Receiver(config,config["datasets"],tmp_path/"output",inspect=True)
    paths=[("properties","integrity","method"),("properties","integrity","value"),
           ("links",0,"rel"),("links",0,"href"),("links",0,"length"),
           ("properties","metadata_id"),("properties","pubtime"),("id",)]
    cases=0
    for path in paths:
        for value in (None,False,0,[],{},["unexpected"]):
            message=copy.deepcopy(notifications[0]["payload"])
            parent=message
            for key in path[:-1]: parent=parent[key]
            parent[path[-1]]=value
            raw=json.dumps(message,separators=(",",":")).encode()
            assert r.handle(notifications[0]["topic"],raw)=="rejected"
            cases+=1
    assert r.stats["rejected"]==cases
    assert r.handle(notifications[0]["topic"],json.dumps(notifications[0]["payload"]).encode())=="accepted"


def test_file_sha256_does_not_require_python311_api(tmp_path,monkeypatch):
    body=b"test chunk\0"*220000
    path=tmp_path/"large-file";path.write_bytes(body)
    monkeypatch.delattr(hashlib,"file_digest",raising=False)
    assert receiver.file_sha256(path)==hashlib.sha256(body).hexdigest()


def test_list_uses_default_tcp_transport(config,tmp_path,capsys):
    config["brokers"]["france"].pop("transport")
    path=tmp_path/"config.json";path.write_text(json.dumps(config))
    assert receiver.main(["list","--config",str(path)])==0
    output=json.loads(capsys.readouterr().out)
    assert output["brokers"]["france"]["transport"]=="tcp"
