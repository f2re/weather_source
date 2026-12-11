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
