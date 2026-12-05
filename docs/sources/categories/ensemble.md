# Ансамблевые прогнозы / ensemble

В этой категории **4** источников. / **4** sources in this category.

## 🇷🇺 Русский

| Источник | Описание | Категории | Доступ | Протоколы | Форматы | Оперативный |
|---|---|---|---|---|---|---:|
| 🟢 [ECMWF Open Data](../generated/ecmwf-open-data.md) | Бесплатный оперативный набор детерминированных и ансамблевых прогнозов ECMWF. | Численные модели прогноза, Ансамблевые прогнозы | открытый без регистрации | https, s3 | GRIB2 | да |
| 🟢 [NOAA/NCEP NOMADS](../generated/noaa-nomads.md) | Оперативный и архивный доступ к продуктам численного прогноза NOAA/NCEP. | Численные модели прогноза, Ансамблевые прогнозы, analysis | открытый без регистрации | https, opendap | GRIB2, NetCDF | да |
| 🟢 [EnSL-AV / ПЛАВ20 — ансамблевая продукция через WIS2](../generated/ru-hmc-enslav-wis2.md) | Вероятности, квантили, средние по ансамблю и разброс среднесрочных прогнозов российской системы ПЛАВ20. | Численные модели прогноза, Ансамблевые прогнозы, Прогностические поля, Российские модели и расчётные системы | открытый без регистрации | wis2, mqtt, http, https, ogc-api | GRIB2, WIS2-Notification-Message, WCMP2 | да |
| 🟡 [Архив внутрисезонных прогнозов и рефоркастов ПЛАВ HMCR в ECDS](../generated/ru-hmcr-s2s-ecds.md) | Российская продукция HMCR/RUMS в S2S: прогнозы с задержкой открытого доступа и ретроспективные прогнозы в GRIB2. | Численные модели прогноза, Ансамблевые прогнозы, archive, Климат и архивы, Российские модели и расчётные системы | бесплатный после регистрации | https, api | GRIB2 | да |

## 🇬🇧 English

| Source | Description | Categories | Access | Protocols | Formats | Operational |
|---|---|---|---|---|---|---:|
| 🟢 [ECMWF Open Data](../generated/ecmwf-open-data.md) | Free operational subset of ECMWF deterministic and ensemble forecasts. | nwp, ensemble | `open` | https, s3 | GRIB2 | yes |
| 🟢 [NOMADS](../generated/noaa-nomads.md) | Operational and archive access to NOAA/NCEP numerical weather prediction products. | nwp, ensemble, analysis | `open` | https, opendap | GRIB2, NetCDF | yes |
| 🟢 [EnSL-AV / SLAV20 ensemble products via WIS2](../generated/ru-hmc-enslav-wis2.md) | Probabilities, percentiles, ensemble means and spread from the Russian medium-range SLAV20 system. | nwp, ensemble, forecast, russian-models | `open` | wis2, mqtt, http, https, ogc-api | GRIB2, WIS2-Notification-Message, WCMP2 | yes |
| 🟡 [HMCR SL-AV subseasonal forecasts and reforecasts in ECDS](../generated/ru-hmcr-s2s-ecds.md) | Russian HMCR/RUMS contribution to S2S, with delayed forecasts and historical reforecasts in GRIB2. | nwp, ensemble, archive, climate, russian-models | `registration` | https, api | GRIB2 | yes |
