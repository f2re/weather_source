# TIGGE — архив ECMWF ECDS / WMO / TIGGE archive — ECMWF ECDS / WMO

> **Русская версия ниже является самостоятельной технической карточкой.** English reference follows after it.

`ecmwf-tigge-archive` · 🟡 **резервный/региональный / secondary** · неоперативный / non-operational · проверено / verified **2026-12-11**

---

## 🇷🇺 Русский

### Что это

Архив TIGGE; оперативные прогнозы прошлых выпусков. Формат: GRIB2.

**Поставщик:** ECMWF ECDS / WMO  
**Статус:** официальный источник; приоритет — **резервный/региональный**.  
**Категории:** archive, Архивные GRIB2, Численные модели прогноза, Ансамблевые прогнозы.  

### Что можно получить и когда использовать

Проверять фактические даты, редакцию GRIB и лицензию. Параметры доступа: catalog/grib2-access.json; запуск: examples/python/grib2_archive.py. Не подменять модель, сетку или класс данных.

Эта карточка подходит для выбора источника по покрытию, оперативности, способу автоматизации и нативным форматам. Для критического приёма предпочтительны официальные машинные endpoints и сохранение исходного сообщения/файла.

### Операционные характеристики

| Параметр | Значение |
|---|---|
| Географическое покрытие | global |
| Периодичность/режим обновления | Dataset and archive dependent |
| Типичная задержка | Historical access; check provider release schedule |
| Архив | From October 2006; centres and periods differ. |
| Надёжность | `medium` |
| Удобство автоматизации | `high` |
| Протоколы | `https`, `api` |
| Форматы | `GRIB2` |

### Доступ и ограничения

- **Уровень доступа:** бесплатный после регистрации (`registration`).
- **Авторизация:** Provider account, accepted terms and credentials as applicable.
- **Лицензия/условия:** Provider dataset terms and attribution apply; no blanket redistribution permission.

### Точки доступа

| Endpoint | Протокол | Назначение | Health-check | URL |
|---|---|---|---:|---|
| Archive catalogue / endpoint | `https` | Historical discovery or payload root; see catalog/grib2-access.json | нет | [открыть / open](https://ecds.ecmwf.int/datasets/tigge-forecasts?tab=download) |

### ПО, библиотеки и декодеры

- [ecCodes](https://github.com/ecmwf/eccodes) — GRIB edition and message metadata.
- [cdsapi](https://github.com/ecmwf/cdsapi) — Provider API.
- **Быстрый выбор декодера по формату:** ecCodes / wgrib2 / cfgrib.

### Рекомендуемый алгоритм автоматического приёма

1. Работать через официальный API с явными параметрами времени, области и продукта; соблюдать квоты и rate limit.
2. Сохранять исходный файл вместе с временем получения, URL/идентификатором продукта и контрольной суммой.
3. Декодировать нативный формат стандартными средствами: ecCodes / wgrib2 / cfgrib.
4. Контролировать не только доступность endpoint, но и свежесть данных; для критического контура держать независимый fallback.

### Официальная документация

- [https://ecds.ecmwf.int/datasets/tigge-forecasts?tab=overview](https://ecds.ecmwf.int/datasets/tigge-forecasts?tab=overview)
- [https://github.com/f2re/weather_source/blob/main/docs/sources/grib2-archives.md](https://github.com/f2re/weather_source/blob/main/docs/sources/grib2-archives.md)

### Для ИИ-агента

- Источник истины для этой карточки: `catalog/sources/grib2-archives.yaml` → `id: ecmwf-tigge-archive`.
- Для оперативного контура учитывать: `tier=secondary`, `operational=false`, `access.level=registration`, `automation=high`, `reliability=medium`.
- Не выводить доступность только из названия поставщика: проверять endpoint, права, формат, задержку и свежесть.

---

## 🇬🇧 English

### What it is

TIGGE historical operational forecast; GRIB2. Choose origin, forecast_type, level_type, variable, year/month/day, time, leadtime_hour, member and grid in the current form. Copy Show API request code verbatim; not full native IFS.

**Provider:** ECMWF ECDS / WMO  
**Status:** official; tier **secondary**.  
**Categories:** archive, grib2-archive, nwp, ensemble.  

### What it provides and when to use it

Choose origin, forecast_type, level_type, variable, year/month/day, time, leadtime_hour, member and grid in the current form. Copy Show API request code verbatim; not full native IFS. See catalog/grib2-access.json and examples/python/grib2_archive.py.

Use this record to select the feed by geographic coverage, latency, machine access, native formats and operational suitability.

### Operational characteristics

| Field | Value |
|---|---|
| Coverage | global |
| Update cadence | Dataset and archive dependent |
| Typical latency | Historical access; check provider release schedule |
| Archive | From October 2006; centres and periods differ. |
| Reliability | `medium` |
| Automation | `high` |
| Protocols | `https`, `api` |
| Formats | `GRIB2` |

### Access and restrictions

- **Access level:** `registration`.
- **Authentication:** Provider account, accepted terms and credentials as applicable.
- **Terms/licensing:** Provider dataset terms and attribution apply; no blanket redistribution permission.

### Endpoints

| Endpoint | Protocol | Role | Health check | URL |
|---|---|---|---:|---|
| Archive catalogue / endpoint | `https` | Historical discovery or payload root; see catalog/grib2-access.json | no | [открыть / open](https://ecds.ecmwf.int/datasets/tigge-forecasts?tab=download) |

### Software and decoders

- [ecCodes](https://github.com/ecmwf/eccodes) — GRIB edition and message metadata.
- [cdsapi](https://github.com/ecmwf/cdsapi) — Provider API.

### Recommended ingestion flow

1. Use the official API with explicit product/time/area parameters and respect quotas and rate limits.
2. Preserve the raw payload together with receive time, source URL/product identifier and checksum.
3. Decode native payloads with standards-aware tools such as ecCodes / wgrib2 / cfgrib.
4. Monitor data freshness, not just endpoint reachability, and configure an independent fallback for critical ingestion.

### Official/reference documentation

- [https://ecds.ecmwf.int/datasets/tigge-forecasts?tab=overview](https://ecds.ecmwf.int/datasets/tigge-forecasts?tab=overview)
- [https://github.com/f2re/weather_source/blob/main/docs/sources/grib2-archives.md](https://github.com/f2re/weather_source/blob/main/docs/sources/grib2-archives.md)

### Agent note

Authoritative record: `catalog/sources/grib2-archives.yaml` → `id: ecmwf-tigge-archive`. Treat this Markdown as a generated view; never override the YAML record from prose.
