from datetime import date
from pathlib import Path
import sys
import bz2
import pytest

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"examples/python"))
from grib2_archive import make_plan, registry, validate_grib2

def test_registry_and_plan():
    sources=registry()
    assert len(sources)==19
    s=sources["noaa-gfs-s3-archive"]
    jobs=make_plan(s,date(2024,6,1),date(2024,6,2),[0,12],[0,24])
    assert len(jobs)==8
    assert jobs[0]["urls"][0].endswith("gfs.20240601/00/atmos/gfs.t00z.pgrb2.0p25.f000")
    assert jobs[-1]["valid"].startswith("2024-06-03T12")
    valid=make_plan(s,date(2024,6,1),date(2024,6,1),[0],[24],basis="valid")
    assert valid[0]["init"].startswith("2024-05-31")
    with pytest.raises(ValueError):
        make_plan(s,date(2024,6,1),date(2024,6,2),[0,12],[0,24],max_files=1)
    with pytest.raises(ValueError):
        make_plan(s,date(2024,6,1),date(2024,6,1),[0],[0],options={"resolution":"bad"})

def test_icon_template():
    s=registry()["dwd-icon-eu-grib-archive"]
    jobs=make_plan(s,date(2026,2,11),date(2026,2,11),[0],[1])
    assert jobs[0]["urls"][0].endswith("2026-02-11T00/t_2m/icon-eu_europe_regular-lat-lon_single-level_2026021100_001_T_2M.grib2.bz2")

def test_framing(tmp_path):
    # Synthetic framing only, not a meteorologically decodable message.
    message=b"GRIB"+b"\0\0\0\x02"+(23).to_bytes(8,"big")+b"abc7777"
    target=tmp_path/"example"
    target.write_bytes(message*2)
    assert validate_grib2(target)==2
    target.write_bytes(bz2.compress(message))
    assert validate_grib2(target)==1
    target.write_bytes(message[:-1])
    with pytest.raises(ValueError):
        validate_grib2(target)
    target.write_bytes(message[:7]+b"\x01"+message[8:])
    with pytest.raises(ValueError):
        validate_grib2(target)
    target.write_bytes(message)
    with pytest.raises(ValueError):
        validate_grib2(target,max_unpacked=22)

def test_registry_ids_and_md2_match():
    import json
    import yaml
    root=Path(__file__).resolve().parents[1]
    data=json.loads((root/"catalog/grib2-access.json").read_text(encoding="utf-8"))
    md2=(root/"catalog/grib2-agent.md2").read_text(encoding="utf-8")
    fence=chr(96)*3
    embedded=json.loads(md2.split("## Machine registry (JSON)\n\n"+fence+"json\n",1)[1].split("\n"+fence,1)[0])
    assert data==embedded
    index=yaml.safe_load((root/"catalog/sources.yaml").read_text(encoding="utf-8"))
    ids={item["id"] for name in index["files"] for item in yaml.safe_load((root/name).read_text(encoding="utf-8"))["sources"]}
    assert set(registry())<=ids

def test_selection_preserves_messages(tmp_path):
    from grib2_select import parse_filters,select
    a=b"GRIB"+b"\0\0\0\x02"+(23).to_bytes(8,"big")+b"abc7777"
    b=a.replace(b"abc",b"xyz")
    src=tmp_path/"src"
    src.write_bytes(bz2.compress(a+b))
    dest=tmp_path/"selected"
    result=select([src],dest,parse_filters(["shortName=t,u"]),100,100,100,lambda msg,keys: {"shortName":"t" if msg==a else "z"})
    assert result["matched_messages"]==1 and dest.read_bytes()==a
    with pytest.raises(ValueError):
        select([src],tmp_path/"missing",parse_filters(["shortName=tp"]),100,100,100,lambda msg,keys: {"shortName":"t"})
    assert not (tmp_path/"missing.part").exists()
