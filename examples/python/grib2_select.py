#!/usr/bin/env python3
"""Select original GRIB2 messages by decoded keys; no regridding or conversion."""
from __future__ import annotations
import argparse
import bz2
import gzip
import hashlib
import json
from pathlib import Path

def messages(path, max_message=256*1024**2, max_total=20*1024**3):
    with path.open("rb") as f:
        magic=f.read(3)
    opener=bz2.open if magic==b"BZh" else gzip.open if magic[:2]==b"\x1f\x8b" else open
    total=0
    with opener(path,"rb") as f:
        while True:
            head=f.read(16)
            if not head:
                return
            if len(head)!=16 or head[:4]!=b"GRIB" or head[7]!=2:
                raise ValueError("input is not pure GRIB2")
            size=int.from_bytes(head[8:16],"big")
            if not 20<=size<=max_message or total+size>max_total:
                raise ValueError("invalid length or input limit exceeded")
            body=f.read(size-16)
            if len(body)!=size-16 or body[-4:]!=b"7777":
                raise ValueError("truncated GRIB message")
            total+=size
            yield head+body

def parse_filters(raw):
    filters={}
    for item in raw:
        key,sep,val=item.partition("=")
        if not sep or not key or not val or key in filters:
            raise ValueError("use unique --match KEY=VALUE[,VALUE]")
        filters[key]=set(val.split(","))
    return filters

def select(inputs,target,filters,max_input,max_output,max_message,decode):
    if target.exists():
        raise FileExistsError(target)
    target.parent.mkdir(parents=True,exist_ok=True)
    tmp=target.with_name(target.name+".part")
    matched=scanned=count=written=0
    digest=hashlib.sha256()
    with tmp.open("xb") as out:
        try:
            for path in inputs:
                for msg in messages(path,max_message,max_input-scanned):
                    scanned+=len(msg)
                    count+=1
                    keys=decode(msg,filters.keys())
                    if not all(keys.get(key) in values for key,values in filters.items()):
                        continue
                    if written+len(msg)>max_output:
                        raise ValueError("output byte limit exceeded")
                    out.write(msg)
                    digest.update(msg)
                    written+=len(msg)
                    matched+=1
            if not matched:
                raise ValueError("no messages matched; check source-specific keys")
            out.flush()
        except BaseException:
            out.close()
            tmp.unlink(missing_ok=True)
            raise
    if target.exists():
        tmp.unlink(missing_ok=True)
        raise FileExistsError(target)
    tmp.rename(target)
    return {"status":"selected","input":[str(p) for p in inputs],"path":str(target),"scanned_messages":count,"matched_messages":matched,"bytes":written,"sha256":digest.hexdigest(),"filters":{k:sorted(v) for k,v in filters.items()}}

def decoder(msg,keys):
    from eccodes import codes_new_from_message,codes_get,codes_release,codes_is_defined,codes_is_missing
    handle=codes_new_from_message(msg)
    try:
        return {key:str(codes_get(handle,key)) for key in keys if codes_is_defined(handle,key) and not codes_is_missing(handle,key)}
    finally:
        codes_release(handle)

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("inputs",type=Path,nargs="+")
    p.add_argument("--out",type=Path,required=True)
    p.add_argument("--match",action="append",required=True,help="KEY=VALUE[,VALUE]; AND across keys, OR within values")
    p.add_argument("--max-input-gib",type=float,default=20)
    p.add_argument("--max-output-gib",type=float,default=5)
    p.add_argument("--max-message-mib",type=int,default=256)
    a=p.parse_args()
    if min(a.max_input_gib,a.max_output_gib,a.max_message_mib)<=0:
        p.error("positive limits required")
    result=select(a.inputs,a.out,parse_filters(a.match),int(a.max_input_gib*1024**3),int(a.max_output_gib*1024**3),a.max_message_mib*1024**2,decoder)
    print(json.dumps(result,ensure_ascii=False))
if __name__=="__main__":
    main()
