# Отдельные продукты ПЛАВ через шлюз DWD GTS–WIS2 / Selected Russian SL-AV GTS products through DWD WIS2 gateway

> **Русская версия ниже является самостоятельной технической карточкой.** English reference follows after it.

`ru-hmc-plav-dwd-gts` · 🟡 **резервный/региональный / secondary** · оперативный / operational · проверено / verified **2026-12-05**

---

## 🇷🇺 Русский

### Что это

Проверенный дополнительный канал конкретного российского прогностического бюллетеня HHXB85RUMS с загрузкой по HTTPS с DWD.

**Поставщик:** Hydrometcentre of Russia; WIS2 gateway operated by Deutscher Wetterdienst  
**Статус:** официальный источник; приоритет — **резервный/региональный**.  
**Категории:** Численные модели прогноза, Прогностические поля, Российские модели и расчётные системы.  

### Что можно получить и когда использовать

Проверены metadata_id urn:x-wmo:md:int.wmo.wis::HHXB85RUMS и тема cache/a/wis2/de-dwd-gts-to-wis2/data/core/H/H/X/B/85/RUMS. Скачан GRIB1 размером 39869 байт: центр 4/rums, процесс 13, высота поверхности 850 гПа, +6 ч; SHA-512 совпал с WNM. Проверка одного бюллетеня не разрешает автоматически все продукты RUMS. Маршрут отделён от профилей приёмника нативных WIS2-наборов. Адрес файла шлюза получать из свежего уведомления, а не собирать по датированному примеру.

Эта карточка подходит для выбора источника по покрытию, оперативности, способу автоматизации и нативным форматам. Для критического приёма предпочтительны официальные машинные endpoints и сохранение исходного сообщения/файла.

### Операционные характеристики

| Параметр | Значение |
|---|---|
| Географическое покрытие | Global hemispheric exchange product; observed GRIB grid 1.5 degrees |
| Периодичность/режим обновления | WMC Moscow exchange schedule; tested bulletin is 850 hPa geopotential height at +6 h |
| Типичная задержка | Sample 2026-12-05 00 UTC was published at 03:17 UTC; this is one observation, not an SLA |
| Архив | Recent GTS gateway objects; retention and completeness are not a permanent archive guarantee |
| Надёжность | `medium` |
| Удобство автоматизации | `high` |
| Протоколы | `wis2`, `mqtt`, `https`, `ogc-api` |
| Форматы | `GRIB1`, `WIS2-Notification-Message` |

### Доступ и ограничения

- **Уровень доступа:** открытый без регистрации (`open`).
- **Авторизация:** Public core WIS2 notifications and anonymous DWD HTTPS payloads.
- **Лицензия/условия:** WMO core data policy; credit Russian producer and DWD distribution.

### Точки доступа

| Endpoint | Протокол | Назначение | Health-check | URL |
|---|---|---|---:|---|
| Official WMC product-to-bulletin mapping | `https` | model-and-product-provenance | да | [открыть / open](https://meteoinfo.ru/en/wmc-moscow-products) |
| Canadian replay for exact HHXB85RUMS | `ogc-api` | bounded-notification-recovery | да | [открыть / open](https://wis2-grep.weather.gc.ca/collections/wis2-notification-messages/items?f=json&metadata_id=urn:x-wmo:md:int.wmo.wis::HHXB85RUMS&limit=1&sortby=-pubtime) |

### ПО, библиотеки и декодеры

- [ecCodes](https://github.com/ecmwf/eccodes) — GRIB1 forecast decoding.
- **Быстрый выбор декодера по формату:** ecCodes / wgrib2 / cfgrib.

### Рекомендуемый алгоритм автоматического приёма

1. Подписаться на нужную WIS2/MQTT-тему, принимать уведомления и скачивать payload по указанной HTTP(S)-ссылке canonical/update; при cache=false ссылка может вести к исходному узлу.
2. Сохранять исходный файл вместе с временем получения, URL/идентификатором продукта и контрольной суммой.
3. Декодировать нативный формат стандартными средствами: ecCodes / wgrib2 / cfgrib.
4. Контролировать не только доступность endpoint, но и свежесть данных; для критического контура держать независимый fallback.

### Официальная документация

- [https://meteoinfo.ru/en/wmc-moscow-products](https://meteoinfo.ru/en/wmc-moscow-products)
- [https://wis2-grep.weather.gc.ca/collections/wis2-notification-messages](https://wis2-grep.weather.gc.ca/collections/wis2-notification-messages)

### Для ИИ-агента

- Источник истины для этой карточки: `catalog/sources/russian-nwp.yaml` → `id: ru-hmc-plav-dwd-gts`.
- Для оперативного контура учитывать: `tier=secondary`, `operational=true`, `access.level=open`, `automation=high`, `reliability=medium`.
- Не выводить доступность только из названия поставщика: проверять endpoint, права, формат, задержку и свежесть.

---

## 🇬🇧 English

### What it is

A verified alternative for the specific Russian HHXB85RUMS forecast bulletin, delivered from DWD over HTTPS.

**Provider:** Hydrometcentre of Russia; WIS2 gateway operated by Deutscher Wetterdienst  
**Status:** official; tier **secondary**.  
**Categories:** nwp, forecast, russian-models.  

### What it provides and when to use it

Verified metadata_id urn:x-wmo:md:int.wmo.wis::HHXB85RUMS; topic cache/a/wis2/de-dwd-gts-to-wis2/data/core/H/H/X/B/85/RUMS. Downloaded 39869-byte GRIB1 with centre 4/rums, process 13, height at 850 hPa and +6 h; WNM SHA-512 matched. This is one verified bulletin, not an allowlist for every RUMS product. Kept separate from native WIS2 receiver profiles. Gateway object URLs must be taken from current notifications, not constructed from the dated sample.

Use this record to select the feed by geographic coverage, latency, machine access, native formats and operational suitability.

### Operational characteristics

| Field | Value |
|---|---|
| Coverage | Global hemispheric exchange product; observed GRIB grid 1.5 degrees |
| Update cadence | WMC Moscow exchange schedule; tested bulletin is 850 hPa geopotential height at +6 h |
| Typical latency | Sample 2026-12-05 00 UTC was published at 03:17 UTC; this is one observation, not an SLA |
| Archive | Recent GTS gateway objects; retention and completeness are not a permanent archive guarantee |
| Reliability | `medium` |
| Automation | `high` |
| Protocols | `wis2`, `mqtt`, `https`, `ogc-api` |
| Formats | `GRIB1`, `WIS2-Notification-Message` |

### Access and restrictions

- **Access level:** `open`.
- **Authentication:** Public core WIS2 notifications and anonymous DWD HTTPS payloads.
- **Terms/licensing:** WMO core data policy; credit Russian producer and DWD distribution.

### Endpoints

| Endpoint | Protocol | Role | Health check | URL |
|---|---|---|---:|---|
| Official WMC product-to-bulletin mapping | `https` | model-and-product-provenance | yes | [открыть / open](https://meteoinfo.ru/en/wmc-moscow-products) |
| Canadian replay for exact HHXB85RUMS | `ogc-api` | bounded-notification-recovery | yes | [открыть / open](https://wis2-grep.weather.gc.ca/collections/wis2-notification-messages/items?f=json&metadata_id=urn:x-wmo:md:int.wmo.wis::HHXB85RUMS&limit=1&sortby=-pubtime) |

### Software and decoders

- [ecCodes](https://github.com/ecmwf/eccodes) — GRIB1 forecast decoding.

### Recommended ingestion flow

1. Subscribe to the required WIS2/MQTT topic and follow the advertised canonical/update HTTP(S) link; cache=false may retain the origin URL.
2. Preserve the raw payload together with receive time, source URL/product identifier and checksum.
3. Decode native payloads with standards-aware tools such as ecCodes / wgrib2 / cfgrib.
4. Monitor data freshness, not just endpoint reachability, and configure an independent fallback for critical ingestion.

### Official/reference documentation

- [https://meteoinfo.ru/en/wmc-moscow-products](https://meteoinfo.ru/en/wmc-moscow-products)
- [https://wis2-grep.weather.gc.ca/collections/wis2-notification-messages](https://wis2-grep.weather.gc.ca/collections/wis2-notification-messages)

### Agent note

Authoritative record: `catalog/sources/russian-nwp.yaml` → `id: ru-hmc-plav-dwd-gts`. Treat this Markdown as a generated view; never override the YAML record from prose.
