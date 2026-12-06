#!/usr/bin/env python3
"""Elektro-L: read-only discovery, verified HRIT ingestion and scientific decoding."""
import argparse
import hashlib
import json
import os
import re
import sys
import tempfile
import zipfile
from datetime import datetime, timezone
from ftplib import FTP
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import urlopen

BASE = 'https://data.nolle.engineering'
STAC = 'https://api.gptl.ru/stac/api/v1/catalogs/roscosmos-opendata/collections'
WIS = 'https://wis2-gdc.weather.gc.ca/collections/wis2-discovery-metadata/items'
BANDS = ('00_6','00_7','00_9','03_8','06_4','08_0','08_7','09_7','10_7','11_9')
SLOT = re.compile(r'\d{8}T\d{4}\Z')
SEG = re.compile(r'-(\d{2}_\d)_\w+-(\d{6})___-\d{12}-(?:C_|__)\Z')
MAX_BYTES = 120_000_000


def require(ok, message):
    if not ok:
        raise ValueError(message)


def get_json(url):
    with urlopen(url, timeout=30) as response:
        return json.loads(response.read(8_000_001))


def slot_url(slot):
    require(bool(SLOT.fullmatch(slot)), 'invalid slot identifier')
    datetime.strptime(slot, '%Y%m%dT%H%M')
    return f'{BASE}/products/{slot}'


def list_slots():
    return get_json(BASE + '/data/latest/products.json')['slots']


def get_result(slot=None):
    if slot is None:
        slot = next((x['slot'] for x in list_slots() if (x.get('hrit') or {}).get('complete')), None)
        require(slot is not None, 'no complete HRIT slot in index; try list')
    result = get_json(slot_url(slot) + '/result.json')
    require(result.get('slot') == slot, 'slot mismatch')
    return result


def verify(path, expected_slot=None):
    """Reject incomplete archives, unsafe paths, wrong hashes and segment sets."""
    with zipfile.ZipFile(path) as z:
        infos = z.infolist()
        names = [x.filename for x in infos]
        require(len(names) == len(set(names)), 'duplicate ZIP members')
        require(sum(x.file_size for x in infos) <= MAX_BYTES, 'archive too large')
        require(all(not n.startswith('/') and '\\' not in n and '..' not in n.split('/') for n in names), 'unsafe archive path')
        man = json.loads(z.read('manifest.json'))
        require(man.get('complete') is True, 'incomplete HRIT archive')
        if expected_slot:
            require(man.get('slot') == expected_slot, 'manifest slot mismatch')
        files = man['files']
        require(len(files) == 62, 'expected 60 segments + PRO + EPI')
        hrit = [n for n in names if n.startswith('HRIT/') and not n.endswith('/')]
        declared = [x['name'] for x in files]
        require(len(declared) == len(set(declared)) and set(declared) == set(hrit), 'manifest/ZIP mismatch')
        for f in files:
            require(f.get('complete') is True, 'incomplete file: ' + f['name'])
            data = z.read(f['name'])
            require(hashlib.sha256(data).hexdigest() == f['sha256'], 'hash mismatch: ' + f['name'])
            if 'bytes' in f:
                require(len(data) == f['bytes'], 'size mismatch')
        require(sum('-PRO______-' in n for n in hrit) == 1 and sum('-EPI______-' in n for n in hrit) == 1, 'missing or duplicate PRO/EPI')
        for band in BANDS:
            segs = [int(m[2]) for n in hrit if (m := SEG.search(n)) and m[1] == band]
            require(sorted(segs) == list(range(1,7)), 'bad segment set: ' + band)
        for name in ('calibration.json','projection.json'):
            json.loads(z.read(name))
        return man


def fetch(slot, directory):
    result = get_result(slot)
    slot = result['slot']; hrit = result.get('hrit') or {}
    require(hrit.get('complete') is True, 'provider marks archive incomplete')
    name = 'hrit_' + slot + '.zip'
    require(hrit.get('file') == name and 0 < hrit['bytes'] <= MAX_BYTES, 'bad archive metadata')
    directory.mkdir(parents=True, exist_ok=True)
    target = directory / name
    if target.exists():
        verify(target, slot)
        return target
    fd, tmp = tempfile.mkstemp(prefix=name + '.', suffix='.part', dir=directory)
    try:
        with os.fdopen(fd, 'wb') as out, urlopen(slot_url(slot) + '/' + name, timeout=120) as src:
            size = 0
            while chunk := src.read(1024*1024):
                size += len(chunk)
                require(size <= hrit['bytes'], 'download exceeds advertised size')
                out.write(chunk)
        require(size == hrit['bytes'], 'download truncated')
        verify(tmp, slot)
        os.replace(tmp, target)
    finally:
        Path(tmp).unlink(missing_ok=True)
    (directory / (slot + '.result.json')).write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding='utf-8')
    return target


def probe_ftp():
    # Publicly reported service credentials, not personal secrets. No guessing paths.
    with FTP(timeout=20) as ftp:
        ftp.connect(os.getenv('ELEKTRO_FTP_HOST','ntsomz.gptl.ru'), int(os.getenv('ELEKTRO_FTP_PORT','2121')))
        ftp.login(os.getenv('ELEKTRO_FTP_USER','electro'), os.getenv('ELEKTRO_FTP_PASSWORD','electro'))
        ftp.set_pasv(True)
        return ftp.nlst()


def probe_stac(collection=None):
    if collection:
        require(bool(re.fullmatch(r'[A-Za-z0-9_.-]+', collection)), 'invalid collection ID')
        return get_json(STAC + '/' + collection + '/items?limit=1')
    return get_json(STAC + '?limit=100')


def probe_wis():
    return {term: get_json(WIS + '?' + urlencode({'q':term,'f':'json'})) for term in ('Elektro','Electro-L','MSU-GS')}


def decode(path, output):
    """Strict full-slot numerical decode. Satpy defines native GEOS geometry."""
    import numpy as np
    import xarray as xr
    from pyPublicDecompWT import xRITDecompress
    from satpy import Scene
    verify(path)
    with zipfile.ZipFile(path) as z, tempfile.TemporaryDirectory() as tmp:
        man = json.loads(z.read('manifest.json'))
        cal = json.loads(z.read('calibration.json'))['channels']
        proj = json.loads(z.read('projection.json'))
        raw = []
        for name in z.namelist():
            if not name.startswith('HRIT/') or name.endswith('/'):
                continue
            d = z.read(name); basename = Path(name).name
            if basename.endswith('-C_'):
                dec = xRITDecompress(); dec.decompress(d)
                d = bytes(dec.data()); basename = basename[:-2] + '__'
            p = Path(tmp) / basename; p.write_bytes(d); raw.append(str(p))
        scn = Scene(filenames=raw, reader='electrol_hrit')
        scn.load(list(BANDS), calibration='counts')
        scn.load(list(BANDS[3:]), calibration='brightness_temperature')
        from satpy import DataQuery
        ds = xr.Dataset()
        area = None
        for i, band in enumerate(BANDS, 1):
            dn = scn[DataQuery(name=band, calibration='counts')]
            require(dn.shape == (2784,2784), 'unexpected grid: ' + band)
            area = area or dn.attrs['area']
            require(dn.attrs['area'] == area, 'channel geometry mismatch')
            v = np.asarray(dn.values)
            finite = np.isfinite(v)
            require(np.all((v[finite] >= 0) & (v[finite] <= 1023) & (v[finite] == np.floor(v[finite]))), 'invalid 10-bit counts')
            stored = np.where(finite,v,65535).astype('uint16')
            valid = finite & (v > 0)
            empty = not valid.any() or (i == 10 and np.all(v[valid] == 1))
            ds[f'dn_{i:02d}'] = (('y','x'), stored, {'long_name':f'Instrument digital counts channel {i}','grid_mapping':'geos','channel':band})
            if empty:
                valid[:] = False
            ds[f'valid_{i:02d}'] = (('y','x'), valid.astype('uint8'), {'long_name':'Basic count validity; not a complete quality mask','flag_values':[0,1],'flag_meanings':'invalid candidate_valid'})
            if i >= 4:
                bt = np.asarray(scn[DataQuery(name=band, calibration='brightness_temperature')].values, dtype='float32')
                table = cal[str(i)]
                require(len(table['table']) == 1024 and table['unit'] == 'K', 'unexpected IR LUT')
                expected = np.asarray(table['table'], dtype=float)[np.where(valid,stored,0)] * table['scale']
                if valid.any():
                    require(np.isfinite(bt[valid]).all() and np.allclose(bt[valid],expected[valid],rtol=0,atol=0.02), 'Satpy/LUT calibration mismatch: ' + band)
                ds[f'bt_{i:02d}'] = (('y','x'), np.where(valid,bt,np.nan), {'units':'K','standard_name':'brightness_temperature','grid_mapping':'geos','channel':band})
        require(area is not None, 'no geometry')
        x,y = area.get_proj_vectors()
        ds = ds.assign_coords(x=('x',x,{'units':'m','standard_name':'projection_x_coordinate'}), y=('y',y,{'units':'m','standard_name':'projection_y_coordinate'}))
        ds['geos'] = xr.DataArray(0, attrs=area.crs.to_cf())
        ds.attrs.update(Conventions='CF-1.8', platform='Elektro-L3', source='Nolle Engineering HRIT array', slot=str(man.get('slot','')), original_archive=path.name, archive_sha256=hashlib.sha256(path.read_bytes()).hexdigest(), projection_provider_json=json.dumps(proj), visible_calibration='unresolved; counts only', quality_note='Basic validity only; check missing/fill rows independently. Channel 10 may be empty.')
        for var in ds.data_vars:
            if var.startswith('dn_'):
                ds[var].encoding['_FillValue'] = 65535
        output.parent.mkdir(parents=True, exist_ok=True)
        fd, tmpout = tempfile.mkstemp(suffix='.nc', dir=output.parent); os.close(fd)
        try:
            ds.to_netcdf(tmpout, engine='netcdf4')
            os.replace(tmpout, output)
        finally:
            Path(tmpout).unlink(missing_ok=True)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    sub = p.add_subparsers(dest='cmd', required=True)
    sub.add_parser('list'); sub.add_parser('latest'); sub.add_parser('ftp'); sub.add_parser('wis2')
    st = sub.add_parser('stac'); st.add_argument('--collection')
    f = sub.add_parser('fetch'); f.add_argument('--slot'); f.add_argument('--out', type=Path, default=Path('raw'))
    v = sub.add_parser('verify'); v.add_argument('archive', type=Path)
    d = sub.add_parser('decode'); d.add_argument('archive', type=Path); d.add_argument('output', type=Path)
    a = p.parse_args()
    try:
        if a.cmd == 'list': r = list_slots()
        elif a.cmd == 'latest': r = get_json(BASE + '/data/latest/products-latest.json')
        elif a.cmd == 'ftp': r = probe_ftp()
        elif a.cmd == 'stac': r = probe_stac(a.collection)
        elif a.cmd == 'wis2': r = probe_wis()
        elif a.cmd == 'fetch': r = str(fetch(a.slot,a.out))
        elif a.cmd == 'verify': r = verify(a.archive)
        else: decode(a.archive,a.output); r = str(a.output)
        print(json.dumps(r, ensure_ascii=False, indent=2))
        return 0
    except Exception as exc:
        print(f'{type(exc).__name__}: {exc}', file=sys.stderr)
        return 1


if __name__ == '__main__':
    sys.exit(main())
