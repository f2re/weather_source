# ПЛАВ / SL-AV — детерминированные прогнозы через WIS2 / PLAV / SL-AV deterministic forecasts via WIS2

> **Русская версия ниже является самостоятельной технической карточкой.** English reference follows after it.

`ru-hmc-plav-wis2` · 🟢 **основной / primary** · оперативный / operational · проверено / verified **2026-12-05**

---

## 🇷🇺 Русский

### Что это

Глобальные среднесрочные прогностические поля российской системы ПЛАВ10 с точным идентификатором набора WIS2.

**Поставщик:** Roshydromet / Hydrometcentre of Russia / WMC Moscow  
**Статус:** официальный источник; приоритет — **основной**.  
**Категории:** Численные модели прогноза, Прогностические поля, Российские модели и расчётные системы.  

### Что можно получить и когда использовать

Точный metadata_id: urn:wmo:md:ru-roshydromet-wmc:forecast.medium-range.deterministic.global.sl-av. Тема: cache/a/wis2/ru-roshydromet-wmc/data/core/weather/prediction/forecast/medium-range/deterministic/global. В каталоге сохранена прежняя запись ru-roshydromet:wmc-moscow. Расчётная сетка, прежняя сетка обмена WMC и сетка текущего GRIB могут различаться: читать заголовки файла. Часть уведомлений core содержит cache=false; резервный брокер не означает независимое хранилище полей. Объём проверки и протокол: docs/verification/russian-wis2-2026-12-05.md.

Эта карточка подходит для выбора источника по покрытию, оперативности, способу автоматизации и нативным форматам. Для критического приёма предпочтительны официальные машинные endpoints и сохранение исходного сообщения/файла.

### Операционные характеристики

| Параметр | Значение |
|---|---|
| Географическое покрытие | global |
| Периодичность/режим обновления | WIS2 metadata describes 00/06/12/18 UTC; horizons 120/72/240/72 h; individual field availability must be checked |
| Типичная задержка | Not guaranteed; inspect WNM pubtime and GRIB reference time rather than catalogue update time |
| Архив | Short retention at the publisher; WIS2 is notification delivery, not a permanent model archive |
| Надёжность | `high` |
| Удобство автоматизации | `high` |
| Протоколы | `wis2`, `mqtt`, `https`, `http`, `ogc-api` |
| Форматы | `GRIB2`, `WIS2-Notification-Message`, `WCMP2` |

### Доступ и ограничения

- **Уровень доступа:** открытый без регистрации (`open`).
- **Авторизация:** Public Global Brokers use everyone/everyone; published core HTTP payloads are anonymous.
- **Лицензия/условия:** WMO core data policy and producer attribution; preserve original metadata.

### Точки доступа

| Endpoint | Протокол | Назначение | Health-check | URL |
|---|---|---|---:|---|
| DWD GDC SL-AV record | `ogc-api` | discovery-metadata | да | [открыть / open](https://wis2.dwd.de/gdc/collections/wis2-discovery-metadata/items/urn:wmo:md:ru-roshydromet-wmc:forecast.medium-range.deterministic.global.sl-av?f=json) |
| Moscow publisher notifications | `ogc-api` | bounded recent-notification recovery; filter exact metadata_id | нет | [открыть / open](http://wis2box.mecom.ru/oapi/collections/messages/items) |
| Meteo-France Global Broker | `mqtt` | notifications | нет | `mqtts://globalbroker.meteo.fr:8883` |
| Brazil Global Broker | `mqtt` | alternate-notification-path | нет | `mqtts://globalbroker.inmet.gov.br:8883` |

### ПО, библиотеки и декодеры

- [paho-mqtt](https://eclipse.dev/paho/files/paho.mqtt.python/html/) — MQTT v3.1.1/v5 notifications; Python callback API v2.
- [ecCodes](https://github.com/ecmwf/eccodes) — GRIB decoding, centre and forecast checks.
- **Быстрый выбор декодера по формату:** ecCodes / wgrib2 / cfgrib.

### Рекомендуемый алгоритм автоматического приёма

1. Подписаться на нужную WIS2/MQTT-тему, принимать уведомления и скачивать payload по указанной HTTP(S)-ссылке canonical/update; при cache=false ссылка может вести к исходному узлу.
2. Сохранять исходный файл вместе с временем получения, URL/идентификатором продукта и контрольной суммой.
3. Декодировать нативный формат стандартными средствами: ecCodes / wgrib2 / cfgrib.
4. Контролировать не только доступность endpoint, но и свежесть данных; для критического контура держать независимый fallback.

### Официальная документация

- [https://meteoinfo.ru/en/slav-mrf-about](https://meteoinfo.ru/en/slav-mrf-about)
- [https://meteoinfo.ru/en/wmc-moscow-products](https://meteoinfo.ru/en/wmc-moscow-products)
- [https://wis2.dwd.de/gdc/collections/wis2-discovery-metadata/items/urn:wmo:md:ru-roshydromet-wmc:forecast.medium-range.deterministic.global.sl-av?f=json](https://wis2.dwd.de/gdc/collections/wis2-discovery-metadata/items/urn:wmo:md:ru-roshydromet-wmc:forecast.medium-range.deterministic.global.sl-av?f=json)

### Для ИИ-агента

- Источник истины для этой карточки: `catalog/sources/russian-nwp.yaml` → `id: ru-hmc-plav-wis2`.
- Для оперативного контура учитывать: `tier=primary`, `operational=true`, `access.level=open`, `automation=high`, `reliability=high`.
- Не выводить доступность только из названия поставщика: проверять endpoint, права, формат, задержку и свежесть.

---

## 🇬🇧 English

### What it is

Global medium-range forecast fields from the Russian SLAV10 system, identified by an exact WIS2 metadata record.

**Provider:** Roshydromet / Hydrometcentre of Russia / WMC Moscow  
**Status:** official; tier **primary**.  
**Categories:** nwp, forecast, russian-models.  

### What it provides and when to use it

Exact metadata_id: urn:wmo:md:ru-roshydromet-wmc:forecast.medium-range.deterministic.global.sl-av. Topic: cache/a/wis2/ru-roshydromet-wmc/data/core/weather/prediction/forecast/medium-range/deterministic/global. The older ru-roshydromet:wmc-moscow record remains in discovery. Model grid, historical WMC exchange grid and current GRIB grid differ: inspect actual payloads. Some core notifications set cache=false, so alternate brokers do not provide independent payload storage. Verification scope and receipts: docs/verification/russian-wis2-2026-12-05.md.

Use this record to select the feed by geographic coverage, latency, machine access, native formats and operational suitability.

### Operational characteristics

| Field | Value |
|---|---|
| Coverage | global |
| Update cadence | WIS2 metadata describes 00/06/12/18 UTC; horizons 120/72/240/72 h; individual field availability must be checked |
| Typical latency | Not guaranteed; inspect WNM pubtime and GRIB reference time rather than catalogue update time |
| Archive | Short retention at the publisher; WIS2 is notification delivery, not a permanent model archive |
| Reliability | `high` |
| Automation | `high` |
| Protocols | `wis2`, `mqtt`, `https`, `http`, `ogc-api` |
| Formats | `GRIB2`, `WIS2-Notification-Message`, `WCMP2` |

### Access and restrictions

- **Access level:** `open`.
- **Authentication:** Public Global Brokers use everyone/everyone; published core HTTP payloads are anonymous.
- **Terms/licensing:** WMO core data policy and producer attribution; preserve original metadata.

### Endpoints

| Endpoint | Protocol | Role | Health check | URL |
|---|---|---|---:|---|
| DWD GDC SL-AV record | `ogc-api` | discovery-metadata | yes | [открыть / open](https://wis2.dwd.de/gdc/collections/wis2-discovery-metadata/items/urn:wmo:md:ru-roshydromet-wmc:forecast.medium-range.deterministic.global.sl-av?f=json) |
| Moscow publisher notifications | `ogc-api` | bounded recent-notification recovery; filter exact metadata_id | no | [открыть / open](http://wis2box.mecom.ru/oapi/collections/messages/items) |
| Meteo-France Global Broker | `mqtt` | notifications | no | `mqtts://globalbroker.meteo.fr:8883` |
| Brazil Global Broker | `mqtt` | alternate-notification-path | no | `mqtts://globalbroker.inmet.gov.br:8883` |

### Software and decoders

- [paho-mqtt](https://eclipse.dev/paho/files/paho.mqtt.python/html/) — MQTT v3.1.1/v5 notifications; Python callback API v2.
- [ecCodes](https://github.com/ecmwf/eccodes) — GRIB decoding, centre and forecast checks.

### Recommended ingestion flow

1. Subscribe to the required WIS2/MQTT topic and follow the advertised canonical/update HTTP(S) link; cache=false may retain the origin URL.
2. Preserve the raw payload together with receive time, source URL/product identifier and checksum.
3. Decode native payloads with standards-aware tools such as ecCodes / wgrib2 / cfgrib.
4. Monitor data freshness, not just endpoint reachability, and configure an independent fallback for critical ingestion.

### Official/reference documentation

- [https://meteoinfo.ru/en/slav-mrf-about](https://meteoinfo.ru/en/slav-mrf-about)
- [https://meteoinfo.ru/en/wmc-moscow-products](https://meteoinfo.ru/en/wmc-moscow-products)
- [https://wis2.dwd.de/gdc/collections/wis2-discovery-metadata/items/urn:wmo:md:ru-roshydromet-wmc:forecast.medium-range.deterministic.global.sl-av?f=json](https://wis2.dwd.de/gdc/collections/wis2-discovery-metadata/items/urn:wmo:md:ru-roshydromet-wmc:forecast.medium-range.deterministic.global.sl-av?f=json)

### Agent note

Authoritative record: `catalog/sources/russian-nwp.yaml` → `id: ru-hmc-plav-wis2`. Treat this Markdown as a generated view; never override the YAML record from prose.
