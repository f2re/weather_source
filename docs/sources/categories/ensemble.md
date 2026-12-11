# Ансамблевые прогнозы / ensemble

В этой категории **8** источников. / **8** sources in this category.

## 🇷🇺 Русский

| Источник | Описание | Категории | Доступ | Протоколы | Форматы | Оперативный |
|---|---|---|---|---|---|---:|
| 🟢 [ECMWF Open Data](../generated/ecmwf-open-data.md) | Бесплатный оперативный набор детерминированных и ансамблевых прогнозов ECMWF. | Численные модели прогноза, Ансамблевые прогнозы | открытый без регистрации | https, s3 | GRIB2 | да |
| 🟢 [NOAA/NCEP NOMADS](../generated/noaa-nomads.md) | Оперативный и архивный доступ к продуктам численного прогноза NOAA/NCEP. | Численные модели прогноза, Ансамблевые прогнозы, analysis | открытый без регистрации | https, opendap | GRIB2, NetCDF | да |
| 🟡 [CanSIPS — архив ECCC/MSC](../generated/eccc-cansips-hindcast.md) | Архив CanSIPS; ретроспективные прогнозы. Формат: GRIB2. | archive, Архивные GRIB2, Численные модели прогноза, Ансамблевые прогнозы | открытый без регистрации | https | GRIB2 | нет |
| 🟡 [S2S — архив ECMWF ECDS / S2S](../generated/ecmwf-s2s-archive.md) | Архив S2S; оперативные прогнозы прошлых выпусков. Формат: GRIB2. | archive, Архивные GRIB2, Численные модели прогноза, Ансамблевые прогнозы | бесплатный после регистрации | https, api | GRIB2 | нет |
| 🟡 [S2S — архив ECMWF ECDS / S2S](../generated/ecmwf-s2s-reforecasts.md) | Архив S2S; повторные расчёты прогнозов. Формат: GRIB2. | archive, Архивные GRIB2, Численные модели прогноза, Ансамблевые прогнозы | бесплатный после регистрации | https, api | GRIB2 | нет |
| 🟡 [TIGGE — архив ECMWF ECDS / WMO](../generated/ecmwf-tigge-archive.md) | Архив TIGGE; оперативные прогнозы прошлых выпусков. Формат: GRIB2. | archive, Архивные GRIB2, Численные модели прогноза, Ансамблевые прогнозы | бесплатный после регистрации | https, api | GRIB2 | нет |
| 🟡 [GEFSv12 — архив NOAA/NCEP](../generated/noaa-gefs-reforecast.md) | Архив GEFSv12; повторные расчёты прогнозов. Формат: GRIB2. | archive, Архивные GRIB2, Численные модели прогноза, Ансамблевые прогнозы | открытый без регистрации | https, s3 | GRIB2 | нет |
| 🟡 [GEFS — архив NOAA/NCEP](../generated/noaa-gefs-s3-archive.md) | Архив GEFS; оперативные прогнозы прошлых выпусков. Формат: GRIB2. | archive, Архивные GRIB2, Численные модели прогноза, Ансамблевые прогнозы | открытый без регистрации | https, s3 | GRIB2 | нет |

## 🇬🇧 English

| Source | Description | Categories | Access | Protocols | Formats | Operational |
|---|---|---|---|---|---|---:|
| 🟢 [ECMWF Open Data](../generated/ecmwf-open-data.md) | Free operational subset of ECMWF deterministic and ensemble forecasts. | nwp, ensemble | `open` | https, s3 | GRIB2 | yes |
| 🟢 [NOMADS](../generated/noaa-nomads.md) | Operational and archive access to NOAA/NCEP numerical weather prediction products. | nwp, ensemble, analysis | `open` | https, opendap | GRIB2, NetCDF | yes |
| 🟡 [CanSIPS archive — ECCC/MSC](../generated/eccc-cansips-hindcast.md) | CanSIPS historical hindcast; GRIB2. Directory year/month = issue cycle, not arbitrary hindcast year. Inspect GRIB reference/hindcast dates and monthly leads. GDC metadata does not prove old issues online. | archive, grib2-archive, nwp, ensemble | `open` | https | GRIB2 | no |
| 🟡 [S2S archive — ECMWF ECDS / S2S](../generated/ecmwf-s2s-archive.md) | S2S historical operational forecast; GRIB2. Choose centre (including HMCR if available), origin code from form, forecast date, lead, parameter, level/member and GRIB output. Not daily for every centre. | archive, grib2-archive, nwp, ensemble | `registration` | https, api | GRIB2 | no |
| 🟡 [S2S archive — ECMWF ECDS / S2S](../generated/ecmwf-s2s-reforecasts.md) | S2S historical reforecast; GRIB2. Choose reference/model-version date and separate historical reforecast date; use exact generated request. Not operational forecast archive. | archive, grib2-archive, nwp, ensemble | `registration` | https, api | GRIB2 | no |
| 🟡 [TIGGE archive — ECMWF ECDS / WMO](../generated/ecmwf-tigge-archive.md) | TIGGE historical operational forecast; GRIB2. Choose origin, forecast_type, level_type, variable, year/month/day, time, leadtime_hour, member and grid in the current form. Copy Show API request code verbatim; not full native IFS. | archive, grib2-archive, nwp, ensemble | `registration` | https, api | GRIB2 | no |
| 🟡 [GEFSv12 archive — NOAA/NCEP](../generated/noaa-gefs-reforecast.md) | GEFSv12 historical reforecast; GRIB2. List S3 objects by prefix including Days1-10 and Days10-35; select variable/member and inspect all embedded leads. Reference run is usually 00 UTC. | archive, grib2-archive, nwp, ensemble | `open` | https, s3 | GRIB2 | no |
| 🟡 [GEFS archive — NOAA/NCEP](../generated/noaa-gefs-s3-archive.md) | GEFS historical operational forecast; GRIB2. Control/member must be explicit; do not assume all member numbers exist. Other grids and statistics require provider listing. | archive, grib2-archive, nwp, ensemble | `open` | https, s3 | GRIB2 | no |
