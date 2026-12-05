# Прогностические поля / forecast

В этой категории **5** источников. / **5** sources in this category.

## 🇷🇺 Русский

| Источник | Описание | Категории | Доступ | Протоколы | Форматы | Оперативный |
|---|---|---|---|---|---|---:|
| 🟢 [ICON-Ru — региональные расчёты Росгидромета через WIS2](../generated/ru-hmc-icon-wis2.md) | Прогностические поля GRIB российской конфигурации ICON-Ru13/6N29 для Северной Евразии. | Численные модели прогноза, Прогностические поля, Российские модели и расчётные системы, Региональные прогнозы | открытый без регистрации | wis2, mqtt, http, https, ogc-api | GRIB2, WIS2-Notification-Message, WCMP2 | да |
| 🟢 [EnSL-AV / ПЛАВ20 — ансамблевая продукция через WIS2](../generated/ru-hmc-enslav-wis2.md) | Вероятности, квантили, средние по ансамблю и разброс среднесрочных прогнозов российской системы ПЛАВ20. | Численные модели прогноза, Ансамблевые прогнозы, Прогностические поля, Российские модели и расчётные системы | открытый без регистрации | wis2, mqtt, http, https, ogc-api | GRIB2, WIS2-Notification-Message, WCMP2 | да |
| 🟢 [ПЛАВ / SL-AV — детерминированные прогнозы через WIS2](../generated/ru-hmc-plav-wis2.md) | Глобальные среднесрочные прогностические поля российской системы ПЛАВ10 с точным идентификатором набора WIS2. | Численные модели прогноза, Прогностические поля, Российские модели и расчётные системы | открытый без регистрации | wis2, mqtt, https, http, ogc-api | GRIB2, WIS2-Notification-Message, WCMP2 | да |
| 🟡 [Прежний экспорт полусферных прогнозов Гидрометцентра в GRIB](../generated/ru-hmc-legacy-grib.md) | Официальная недельная матрица ссылок на GRIB северного и южного полушарий; актуальная модель и свежесть файлов не установлены. | Численные модели прогноза, Прогностические поля, archive, Российские модели и расчётные системы | условия доступа не проверены | https, http | GRIB | нет |
| 🟡 [Отдельные продукты ПЛАВ через шлюз DWD GTS–WIS2](../generated/ru-hmc-plav-dwd-gts.md) | Проверенный дополнительный канал конкретного российского прогностического бюллетеня HHXB85RUMS с загрузкой по HTTPS с DWD. | Численные модели прогноза, Прогностические поля, Российские модели и расчётные системы | открытый без регистрации | wis2, mqtt, https, ogc-api | GRIB1, WIS2-Notification-Message | да |

## 🇬🇧 English

| Source | Description | Categories | Access | Protocols | Formats | Operational |
|---|---|---|---|---|---|---:|
| 🟢 [Russian ICON-Ru regional forecasts via WIS2](../generated/ru-hmc-icon-wis2.md) | Forecast GRIB fields from the Russian ICON-Ru13/6N29 configuration for northern Eurasia. | nwp, forecast, russian-models, regional | `open` | wis2, mqtt, http, https, ogc-api | GRIB2, WIS2-Notification-Message, WCMP2 | yes |
| 🟢 [EnSL-AV / SLAV20 ensemble products via WIS2](../generated/ru-hmc-enslav-wis2.md) | Probabilities, percentiles, ensemble means and spread from the Russian medium-range SLAV20 system. | nwp, ensemble, forecast, russian-models | `open` | wis2, mqtt, http, https, ogc-api | GRIB2, WIS2-Notification-Message, WCMP2 | yes |
| 🟢 [PLAV / SL-AV deterministic forecasts via WIS2](../generated/ru-hmc-plav-wis2.md) | Global medium-range forecast fields from the Russian SLAV10 system, identified by an exact WIS2 metadata record. | nwp, forecast, russian-models | `open` | wis2, mqtt, https, http, ogc-api | GRIB2, WIS2-Notification-Message, WCMP2 | yes |
| 🟡 [Legacy Hydrometcentre hemispheric GRIB export](../generated/ru-hmc-legacy-grib.md) | Official weekly link matrix for northern/southern hemisphere GRIB files; current model identity and freshness are unverified. | nwp, forecast, archive, russian-models | `unverified` | https, http | GRIB | no |
| 🟡 [Selected Russian SL-AV GTS products through DWD WIS2 gateway](../generated/ru-hmc-plav-dwd-gts.md) | A verified alternative for the specific Russian HHXB85RUMS forecast bulletin, delivered from DWD over HTTPS. | nwp, forecast, russian-models | `open` | wis2, mqtt, https, ogc-api | GRIB1, WIS2-Notification-Message | yes |
