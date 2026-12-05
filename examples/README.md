# Examples / Примеры

These examples are intentionally small building blocks. They demonstrate transport and decoding patterns without hiding provider semantics behind a large framework.

- `python/http_download.py` — bounded streaming HTTPS download with a stable User-Agent.
- `python/wis2_subscribe.py` — MQTT/WIS2 notification subscription skeleton; downloads are deliberately left to a separate HTTP step.
- `python/wis2_russian_models.py` — exact-dataset Russian NWP receiver: live MQTT, bounded recent-message recovery, offline replay, checksum and GRIB validation, persistent deduplication. See the [Russian model guide](../docs/sources/russian-models.md).
- `python/bufr_decode.py` — inspect BUFR keys using ecCodes Python bindings.
- `python/grib_open.py` — open GRIB2 with cfgrib/xarray.
- `python/netcdf_open.py` — inspect NetCDF with xarray without loading the whole dataset into memory.

CI compiles all examples and unit-tests the repository's catalogue helpers. Examples that require provider credentials or large native libraries are not executed against external services on every pull request. Scheduled `source-health.yml` performs lightweight network checks separately.

## Typical environment

```bash
python -m venv .venv
. .venv/bin/activate
pip install requests paho-mqtt xarray cfgrib eccodes
```

System packages may be required for native ecCodes/netCDF/HDF support depending on your platform.

For only the Russian WIS2 receiver, install `pip install -r requirements-wis2.txt`
from the repository root. The default selection is domestic PLAV/EnSL-AV;
Russian-operated ICON-Ru is enabled explicitly with `--models icon-ru` or
`--models all`. `../tests/fixtures/wis2_russian_models.jsonl` contains real dated
notification samples for `replay --inspect`; their remote payload URLs may
expire. Use `recent` to find currently available files.

Перед переносом примера в production добавьте structured logging, retries/backoff, raw-file persistence, checksum, freshness monitoring and provider-specific rate-limit handling.
