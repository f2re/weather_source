# ICON-Ru — региональные расчёты Росгидромета через WIS2 / Russian ICON-Ru regional forecasts via WIS2

> **Русская версия ниже является самостоятельной технической карточкой.** English reference follows after it.

`ru-hmc-icon-wis2` · 🟢 **основной / primary** · оперативный / operational · проверено / verified **2026-12-05**

---

## 🇷🇺 Русский

### Что это

Прогностические поля GRIB российской конфигурации ICON-Ru13/6N29 для Северной Евразии.

**Поставщик:** Roshydromet / Hydrometcentre of Russia / WIPPS DC Moscow  
**Статус:** официальный источник; приоритет — **основной**.  
**Категории:** Численные модели прогноза, Прогностические поля, Российские модели и расчётные системы, Региональные прогнозы.  

### Что можно получить и когда использовать

Точный metadata_id: urn:wmo:md:ru-roshydromet-ladnwp:forecast.short-range.deterministic.limited-area.icon. Тема: cache/a/wis2/ru-roshydromet-ladnwp/data/core/weather/prediction/forecast/short-range/deterministic/limited-area. Российский расчёт на международной модели: включать отдельно от отечественной ПЛАВ. Основная региональная система перешла с COSMO-Ru на ICON-Ru осенью 2025 года. Полная расчётная сетка, частота запусков и горизонт отличаются от открытого поднабора WIS2. В каталоге сохранена прежняя запись ru-roshydromet:wipps-dc.

Эта карточка подходит для выбора источника по покрытию, оперативности, способу автоматизации и нативным форматам. Для критического приёма предпочтительны официальные машинные endpoints и сохранение исходного сообщения/файла.

### Операционные характеристики

| Параметр | Значение |
|---|---|
| Географическое покрытие | Northern Eurasia; WIS2 exchange grid 0.25 x 0.25 degrees |
| Периодичность/режим обновления | 00 and 12 UTC; 3-hour steps to 72 h; precipitation hourly to 48 h then every 3 h |
| Типичная задержка | Not guaranteed; inspect WNM publication and GRIB reference/validity times |
| Архив | Recent publisher files; no long-term open ICON-Ru archive established by this verification |
| Надёжность | `high` |
| Удобство автоматизации | `high` |
| Протоколы | `wis2`, `mqtt`, `http`, `https`, `ogc-api` |
| Форматы | `GRIB2`, `WIS2-Notification-Message`, `WCMP2` |

### Доступ и ограничения

- **Уровень доступа:** открытый без регистрации (`open`).
- **Авторизация:** everyone/everyone on public Global Brokers; anonymous core HTTP payloads.
- **Лицензия/условия:** WMO core data policy and producer attribution.

### Точки доступа

| Endpoint | Протокол | Назначение | Health-check | URL |
|---|---|---|---:|---|
| DWD GDC current ICON-Ru record | `ogc-api` | discovery-metadata | да | [открыть / open](https://wis2.dwd.de/gdc/collections/wis2-discovery-metadata/items/urn:wmo:md:ru-roshydromet-ladnwp:forecast.short-range.deterministic.limited-area.icon?f=json) |
| Official WIS2 product specification | `https` | product-documentation | да | [открыть / open](https://meteoinfo.ru/en/wis2-srf-products-of-wipps-dc-moscow) |
| Meteo-France Global Broker | `mqtt` | notifications | нет | `mqtts://globalbroker.meteo.fr:8883` |

### ПО, библиотеки и декодеры

- [paho-mqtt](https://eclipse.dev/paho/files/paho.mqtt.python/html/) — MQTT subscriber.
- [ecCodes](https://github.com/ecmwf/eccodes) — GRIB2 decoding.
- **Быстрый выбор декодера по формату:** ecCodes / wgrib2 / cfgrib.

### Рекомендуемый алгоритм автоматического приёма

1. Подписаться на нужную WIS2/MQTT-тему, принимать уведомления и скачивать payload по указанной HTTP(S)-ссылке canonical/update; при cache=false ссылка может вести к исходному узлу.
2. Сохранять исходный файл вместе с временем получения, URL/идентификатором продукта и контрольной суммой.
3. Декодировать нативный формат стандартными средствами: ecCodes / wgrib2 / cfgrib.
4. Контролировать не только доступность endpoint, но и свежесть данных; для критического контура держать независимый fallback.

### Официальная документация

- [https://meteoinfo.ru/en/wis2-srf-products-of-wipps-dc-moscow](https://meteoinfo.ru/en/wis2-srf-products-of-wipps-dc-moscow)
- [https://meteoinfo.ru/en/srf-system-about](https://meteoinfo.ru/en/srf-system-about)
- [https://wis2.dwd.de/gdc/collections/wis2-discovery-metadata/items/urn:wmo:md:ru-roshydromet-ladnwp:forecast.short-range.deterministic.limited-area.icon?f=json](https://wis2.dwd.de/gdc/collections/wis2-discovery-metadata/items/urn:wmo:md:ru-roshydromet-ladnwp:forecast.short-range.deterministic.limited-area.icon?f=json)

### Для ИИ-агента

- Источник истины для этой карточки: `catalog/sources/russian-nwp.yaml` → `id: ru-hmc-icon-wis2`.
- Для оперативного контура учитывать: `tier=primary`, `operational=true`, `access.level=open`, `automation=high`, `reliability=high`.
- Не выводить доступность только из названия поставщика: проверять endpoint, права, формат, задержку и свежесть.

---

## 🇬🇧 English

### What it is

Forecast GRIB fields from the Russian ICON-Ru13/6N29 configuration for northern Eurasia.

**Provider:** Roshydromet / Hydrometcentre of Russia / WIPPS DC Moscow  
**Status:** official; tier **primary**.  
**Categories:** nwp, forecast, russian-models, regional.  

### What it provides and when to use it

Exact metadata_id: urn:wmo:md:ru-roshydromet-ladnwp:forecast.short-range.deterministic.limited-area.icon. Topic: cache/a/wis2/ru-roshydromet-ladnwp/data/core/weather/prediction/forecast/short-range/deterministic/limited-area. Russian production using an international model, not a wholly domestic model: opt in separately from PLAV. ICON-Ru replaced the main COSMO-Ru system in autumn 2025. Full-model resolution/cycles/horizon differ from this open WIS2 subset. The older ru-roshydromet:wipps-dc record remains in discovery.

Use this record to select the feed by geographic coverage, latency, machine access, native formats and operational suitability.

### Operational characteristics

| Field | Value |
|---|---|
| Coverage | Northern Eurasia; WIS2 exchange grid 0.25 x 0.25 degrees |
| Update cadence | 00 and 12 UTC; 3-hour steps to 72 h; precipitation hourly to 48 h then every 3 h |
| Typical latency | Not guaranteed; inspect WNM publication and GRIB reference/validity times |
| Archive | Recent publisher files; no long-term open ICON-Ru archive established by this verification |
| Reliability | `high` |
| Automation | `high` |
| Protocols | `wis2`, `mqtt`, `http`, `https`, `ogc-api` |
| Formats | `GRIB2`, `WIS2-Notification-Message`, `WCMP2` |

### Access and restrictions

- **Access level:** `open`.
- **Authentication:** everyone/everyone on public Global Brokers; anonymous core HTTP payloads.
- **Terms/licensing:** WMO core data policy and producer attribution.

### Endpoints

| Endpoint | Protocol | Role | Health check | URL |
|---|---|---|---:|---|
| DWD GDC current ICON-Ru record | `ogc-api` | discovery-metadata | yes | [открыть / open](https://wis2.dwd.de/gdc/collections/wis2-discovery-metadata/items/urn:wmo:md:ru-roshydromet-ladnwp:forecast.short-range.deterministic.limited-area.icon?f=json) |
| Official WIS2 product specification | `https` | product-documentation | yes | [открыть / open](https://meteoinfo.ru/en/wis2-srf-products-of-wipps-dc-moscow) |
| Meteo-France Global Broker | `mqtt` | notifications | no | `mqtts://globalbroker.meteo.fr:8883` |

### Software and decoders

- [paho-mqtt](https://eclipse.dev/paho/files/paho.mqtt.python/html/) — MQTT subscriber.
- [ecCodes](https://github.com/ecmwf/eccodes) — GRIB2 decoding.

### Recommended ingestion flow

1. Subscribe to the required WIS2/MQTT topic and follow the advertised canonical/update HTTP(S) link; cache=false may retain the origin URL.
2. Preserve the raw payload together with receive time, source URL/product identifier and checksum.
3. Decode native payloads with standards-aware tools such as ecCodes / wgrib2 / cfgrib.
4. Monitor data freshness, not just endpoint reachability, and configure an independent fallback for critical ingestion.

### Official/reference documentation

- [https://meteoinfo.ru/en/wis2-srf-products-of-wipps-dc-moscow](https://meteoinfo.ru/en/wis2-srf-products-of-wipps-dc-moscow)
- [https://meteoinfo.ru/en/srf-system-about](https://meteoinfo.ru/en/srf-system-about)
- [https://wis2.dwd.de/gdc/collections/wis2-discovery-metadata/items/urn:wmo:md:ru-roshydromet-ladnwp:forecast.short-range.deterministic.limited-area.icon?f=json](https://wis2.dwd.de/gdc/collections/wis2-discovery-metadata/items/urn:wmo:md:ru-roshydromet-ladnwp:forecast.short-range.deterministic.limited-area.icon?f=json)

### Agent note

Authoritative record: `catalog/sources/russian-nwp.yaml` → `id: ru-hmc-icon-wis2`. Treat this Markdown as a generated view; never override the YAML record from prose.
