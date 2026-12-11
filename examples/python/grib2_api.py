#!/usr/bin/env python3
"""Submit an explicit small CDS/ECDS GRIB request; no credentials in the catalogue."""
import argparse
import json
import os
import hashlib
from pathlib import Path
from grib2_archive import registry, validate_grib2

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--source",required=True)
    p.add_argument("--request",required=True,type=Path,help="exact JSON request from provider form")
    p.add_argument("--out",required=True,type=Path)
    p.add_argument("--max-gib",type=float,default=2,help="post-download limit, NOT network limit")
    a=p.parse_args()
    s=registry()[a.source]
    if s["method"]!="cdsapi":
        p.error("source does not use CDS/ECDS")
    request=json.loads(a.request.read_text(encoding="utf-8"))
    if not isinstance(request,dict) or not request or a.max_gib<=0:
        p.error("nonempty request object and positive budget required")
    if a.out.exists():
        p.error("refusing to overwrite output")
    import cdsapi
    a.out.parent.mkdir(parents=True,exist_ok=True)
    temp=a.out.with_name(a.out.name+".part")
    if temp.exists():
        p.error("partial file already exists")
    try:
        # Use the appropriate provider token via environment or user configuration.
        client=cdsapi.Client(url=s["api_root"],key=os.environ.get("ECDSAPI_KEY" if "ecds." in s["api_root"] else "CDSAPI_KEY"))
        client.retrieve(s["dataset"],request).download(str(temp))
        if temp.stat().st_size>a.max_gib*1024**3:
            raise ValueError("provider result exceeds post-download limit")
        messages=validate_grib2(temp)
        with temp.open("rb") as f:
            digest=hashlib.file_digest(f,"sha256").hexdigest() if hasattr(hashlib,"file_digest") else None
        if a.out.exists():
            raise FileExistsError(a.out)
        temp.rename(a.out)
        print(json.dumps({"source":s["id"],"dataset":s["dataset"],"path":str(a.out),"bytes":a.out.stat().st_size,"messages":messages,"sha256":digest,"request":request,"status":"downloaded_structurally_valid"}))
    finally:
        temp.unlink(missing_ok=True)
if __name__=="__main__":
    main()
