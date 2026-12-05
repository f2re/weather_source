# EnSL-AV / ПЛАВ20 — ансамблевая продукция через WIS2 / EnSL-AV / SLAV20 ensemble products via WIS2

> **Русская версия ниже является самостоятельной технической карточкой.** English reference follows after it.

`ru-hmc-enslav-wis2` · 🟢 **основной / primary** · оперативный / operational · проверено / verified **2026-12-05**

---

## 🇷🇺 Русский

### Что это

Вероятности, квантили, средние по ансамблю и разброс среднесрочных прогнозов российской системы ПЛАВ20.

**Поставщик:** Roshydromet / Hydrometcentre of Russia / WMC Moscow  
**Статус:** официальный источник; приоритет — **основной**.  
**Категории:** Численные модели прогноза, Ансамблевые прогнозы, Прогностические поля, Российские модели и расчётные системы.  

### Что можно получить и когда использовать

Точный metadata_id: urn:wmo:md:ru-roshydromet-wmc:forecast.medium-range.probabilistic.global.sl-av. Тема: cache/a/wis2/ru-roshydromet-wmc/data/core/weather/prediction/forecast/medium-range/probabilistic/global. Запись от 28.10.2026 описывает ПЛАВ20; параметры прежней конфигурации EnSL-AV 0,72 x 0,9 градуса к ней автоматически не относятся. Это производная ансамблевая продукция, а не обещание доступа ко всем членам ансамбля. При сборе прогнозов положительной заблаговременности исключать анализы и нулевой срок.

Эта карточка подходит для выбора источника по покрытию, оперативности, способу автоматизации и нативным форматам. Для критического приёма предпочтительны официальные машинные endpoints и сохранение исходного сообщения/файла.

### Операционные характеристики

| Параметр | Значение |
|---|---|
| Географическое покрытие | global |
| Периодичность/режим обновления | Daily 00 UTC; 3-hour steps through 72 h and 6-hour steps through 240 h, according to current WCMP2 |
| Типичная задержка | Not guaranteed; inspect each WNM pubtime and forecast cycle |
| Архив | Publisher retention only; use the separate HMCR S2S archive for subseasonal research, not as an identical product mirror |
| Надёжность | `high` |
| Удобство автоматизации | `high` |
| Протоколы | `wis2`, `mqtt`, `http`, `https`, `ogc-api` |
| Форматы | `GRIB2`, `WIS2-Notification-Message`, `WCMP2` |

### Доступ и ограничения

- **Уровень доступа:** открытый без регистрации (`open`).
- **Авторизация:** everyone/everyone on public Global Brokers; anonymous core payloads.
- **Лицензия/условия:** WMO core data policy; credit Hydrometcentre of Russia.

### Точки доступа

| Endpoint | Протокол | Назначение | Health-check | URL |
|---|---|---|---:|---|
| DWD GDC ensemble SL-AV record | `ogc-api` | discovery-metadata | да | [открыть / open](https://wis2.dwd.de/gdc/collections/wis2-discovery-metadata/items/urn:wmo:md:ru-roshydromet-wmc:forecast.medium-range.probabilistic.global.sl-av?f=json) |
| Meteo-France Global Broker | `mqtt` | notifications | нет | `mqtts://globalbroker.meteo.fr:8883` |
| Brazil Global Broker | `mqtt` | alternate-notification-path | нет | `mqtts://globalbroker.inmet.gov.br:8883` |

### ПО, библиотеки и декодеры

- [paho-mqtt](https://eclipse.dev/paho/files/paho.mqtt.python/html/) — MQTT subscriber.
- [ecCodes](https://github.com/ecmwf/eccodes) — GRIB2 probabilistic and statistical product decoding.
- **Быстрый выбор декодера по формату:** ecCodes / wgrib2 / cfgrib.

### Рекомендуемый алгоритм автоматического приёма

1. Подписаться на нужную WIS2/MQTT-тему, принимать уведомления и скачивать payload по указанной HTTP(S)-ссылке canonical/update; при cache=false ссылка может вести к исходному узлу.
2. Сохранять исходный файл вместе с временем получения, URL/идентификатором продукта и контрольной суммой.
3. Декодировать нативный формат стандартными средствами: ecCodes / wgrib2 / cfgrib.
4. Контролировать не только доступность endpoint, но и свежесть данных; для критического контура держать независимый fallback.

### Официальная документация

- [https://wis2.dwd.de/gdc/collections/wis2-discovery-metadata/items/urn:wmo:md:ru-roshydromet-wmc:forecast.medium-range.probabilistic.global.sl-av?f=json](https://wis2.dwd.de/gdc/collections/wis2-discovery-metadata/items/urn:wmo:md:ru-roshydromet-wmc:forecast.medium-range.probabilistic.global.sl-av?f=json)
- [https://meteoinfo.ru/en/slav-mrf-about](https://meteoinfo.ru/en/slav-mrf-about)

### Для ИИ-агента

- Источник истины для этой карточки: `catalog/sources/russian-nwp.yaml` → `id: ru-hmc-enslav-wis2`.
- Для оперативного контура учитывать: `tier=primary`, `operational=true`, `access.level=open`, `automation=high`, `reliability=high`.
- Не выводить доступность только из названия поставщика: проверять endpoint, права, формат, задержку и свежесть.

---

## 🇬🇧 English

### What it is

Probabilities, percentiles, ensemble means and spread from the Russian medium-range SLAV20 system.

**Provider:** Roshydromet / Hydrometcentre of Russia / WMC Moscow  
**Status:** official; tier **primary**.  
**Categories:** nwp, ensemble, forecast, russian-models.  

### What it provides and when to use it

Exact metadata_id: urn:wmo:md:ru-roshydromet-wmc:forecast.medium-range.probabilistic.global.sl-av. Topic: cache/a/wis2/ru-roshydromet-wmc/data/core/weather/prediction/forecast/medium-range/probabilistic/global. Current metadata created 2026-10-28 explicitly describes SLAV20; do not substitute the older 0.72 x 0.9 degree EnSL-AV configuration. These are derived ensemble products, not a promise of all individual ensemble members. Reject analysis or zero-lead fields when collecting positive-lead forecasts.

Use this record to select the feed by geographic coverage, latency, machine access, native formats and operational suitability.

### Operational characteristics

| Field | Value |
|---|---|
| Coverage | global |
| Update cadence | Daily 00 UTC; 3-hour steps through 72 h and 6-hour steps through 240 h, according to current WCMP2 |
| Typical latency | Not guaranteed; inspect each WNM pubtime and forecast cycle |
| Archive | Publisher retention only; use the separate HMCR S2S archive for subseasonal research, not as an identical product mirror |
| Reliability | `high` |
| Automation | `high` |
| Protocols | `wis2`, `mqtt`, `http`, `https`, `ogc-api` |
| Formats | `GRIB2`, `WIS2-Notification-Message`, `WCMP2` |

### Access and restrictions

- **Access level:** `open`.
- **Authentication:** everyone/everyone on public Global Brokers; anonymous core payloads.
- **Terms/licensing:** WMO core data policy; credit Hydrometcentre of Russia.

### Endpoints

| Endpoint | Protocol | Role | Health check | URL |
|---|---|---|---:|---|
| DWD GDC ensemble SL-AV record | `ogc-api` | discovery-metadata | yes | [открыть / open](https://wis2.dwd.de/gdc/collections/wis2-discovery-metadata/items/urn:wmo:md:ru-roshydromet-wmc:forecast.medium-range.probabilistic.global.sl-av?f=json) |
| Meteo-France Global Broker | `mqtt` | notifications | no | `mqtts://globalbroker.meteo.fr:8883` |
| Brazil Global Broker | `mqtt` | alternate-notification-path | no | `mqtts://globalbroker.inmet.gov.br:8883` |

### Software and decoders

- [paho-mqtt](https://eclipse.dev/paho/files/paho.mqtt.python/html/) — MQTT subscriber.
- [ecCodes](https://github.com/ecmwf/eccodes) — GRIB2 probabilistic and statistical product decoding.

### Recommended ingestion flow

1. Subscribe to the required WIS2/MQTT topic and follow the advertised canonical/update HTTP(S) link; cache=false may retain the origin URL.
2. Preserve the raw payload together with receive time, source URL/product identifier and checksum.
3. Decode native payloads with standards-aware tools such as ecCodes / wgrib2 / cfgrib.
4. Monitor data freshness, not just endpoint reachability, and configure an independent fallback for critical ingestion.

### Official/reference documentation

- [https://wis2.dwd.de/gdc/collections/wis2-discovery-metadata/items/urn:wmo:md:ru-roshydromet-wmc:forecast.medium-range.probabilistic.global.sl-av?f=json](https://wis2.dwd.de/gdc/collections/wis2-discovery-metadata/items/urn:wmo:md:ru-roshydromet-wmc:forecast.medium-range.probabilistic.global.sl-av?f=json)
- [https://meteoinfo.ru/en/slav-mrf-about](https://meteoinfo.ru/en/slav-mrf-about)

### Agent note

Authoritative record: `catalog/sources/russian-nwp.yaml` → `id: ru-hmc-enslav-wis2`. Treat this Markdown as a generated view; never override the YAML record from prose.
