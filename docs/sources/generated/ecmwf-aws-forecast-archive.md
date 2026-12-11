# IFS — архив ECMWF / IFS archive — ECMWF

> **Русская версия ниже является самостоятельной технической карточкой.** English reference follows after it.

`ecmwf-aws-forecast-archive` · 🟡 **резервный/региональный / secondary** · неоперативный / non-operational · проверено / verified **2026-12-11**

---

## 🇷🇺 Русский

### Что это

Архив IFS; оперативные прогнозы прошлых выпусков. Формат: GRIB2.

**Поставщик:** ECMWF  
**Статус:** официальный источник; приоритет — **резервный/региональный**.  
**Категории:** archive, Архивные GRIB2, Численные модели прогноза.  

### Что можно получить и когда использовать

Проверять фактические даты, редакцию GRIB и лицензию. Параметры доступа: catalog/grib2-access.json; запуск: examples/python/grib2_archive.py. Не подменять модель, сетку или класс данных.

Эта карточка подходит для выбора источника по покрытию, оперативности, способу автоматизации и нативным форматам. Для критического приёма предпочтительны официальные машинные endpoints и сохранение исходного сообщения/файла.

### Операционные характеристики

| Параметр | Значение |
|---|---|
| Географическое покрытие | global |
| Периодичность/режим обновления | Dataset and archive dependent |
| Типичная задержка | Historical access; check provider release schedule |
| Архив | AWS retains longer than live portal; probe exact cycles and completeness. |
| Надёжность | `medium` |
| Удобство автоматизации | `high` |
| Протоколы | `https`, `s3` |
| Форматы | `GRIB2` |

### Доступ и ограничения

- **Уровень доступа:** открытый без регистрации (`open`).
- **Авторизация:** Anonymous HTTPS; verify product-specific rights.
- **Лицензия/условия:** Provider dataset terms and attribution apply; no blanket redistribution permission.

### Точки доступа

| Endpoint | Протокол | Назначение | Health-check | URL |
|---|---|---|---:|---|
| Archive catalogue / endpoint | `https` | Historical discovery or payload root; see catalog/grib2-access.json | нет | [открыть / open](https://ecmwf-forecasts.s3.eu-central-1.amazonaws.com/) |

### ПО, библиотеки и декодеры

- [ecCodes](https://github.com/ecmwf/eccodes) — GRIB edition and message metadata.
- **Быстрый выбор декодера по формату:** ecCodes / wgrib2 / cfgrib.

### Рекомендуемый алгоритм автоматического приёма

1. Использовать S3/object-storage API: листинг по префиксу продукта и времени, затем скачивание только новых объектов.
2. Сохранять исходный файл вместе с временем получения, URL/идентификатором продукта и контрольной суммой.
3. Декодировать нативный формат стандартными средствами: ecCodes / wgrib2 / cfgrib.
4. Контролировать не только доступность endpoint, но и свежесть данных; для критического контура держать независимый fallback.

### Официальная документация

- [https://registry.opendata.aws/ecmwf-forecasts/](https://registry.opendata.aws/ecmwf-forecasts/)
- [https://github.com/f2re/weather_source/blob/main/docs/sources/grib2-archives.md](https://github.com/f2re/weather_source/blob/main/docs/sources/grib2-archives.md)

### Для ИИ-агента

- Источник истины для этой карточки: `catalog/sources/grib2-archives.yaml` → `id: ecmwf-aws-forecast-archive`.
- Для оперативного контура учитывать: `tier=secondary`, `operational=false`, `access.level=open`, `automation=high`, `reliability=medium`.
- Не выводить доступность только из названия поставщика: проверять endpoint, права, формат, задержку и свежесть.

---

## 🇬🇧 English

### What it is

IFS historical operational forecast; GRIB2. For older 06/18 try scda/fc explicitly; newer 50r1 uses oper. Ensemble enfo/ef, probabilities enfo/ep. New 0.1-degree surface/pressure split requires provider listing/client. No assumption of complete native IFS.

**Provider:** ECMWF  
**Status:** official; tier **secondary**.  
**Categories:** archive, grib2-archive, nwp.  

### What it provides and when to use it

For older 06/18 try scda/fc explicitly; newer 50r1 uses oper. Ensemble enfo/ef, probabilities enfo/ep. New 0.1-degree surface/pressure split requires provider listing/client. No assumption of complete native IFS. See catalog/grib2-access.json and examples/python/grib2_archive.py.

Use this record to select the feed by geographic coverage, latency, machine access, native formats and operational suitability.

### Operational characteristics

| Field | Value |
|---|---|
| Coverage | global |
| Update cadence | Dataset and archive dependent |
| Typical latency | Historical access; check provider release schedule |
| Archive | AWS retains longer than live portal; probe exact cycles and completeness. |
| Reliability | `medium` |
| Automation | `high` |
| Protocols | `https`, `s3` |
| Formats | `GRIB2` |

### Access and restrictions

- **Access level:** `open`.
- **Authentication:** Anonymous HTTPS; verify product-specific rights.
- **Terms/licensing:** Provider dataset terms and attribution apply; no blanket redistribution permission.

### Endpoints

| Endpoint | Protocol | Role | Health check | URL |
|---|---|---|---:|---|
| Archive catalogue / endpoint | `https` | Historical discovery or payload root; see catalog/grib2-access.json | no | [открыть / open](https://ecmwf-forecasts.s3.eu-central-1.amazonaws.com/) |

### Software and decoders

- [ecCodes](https://github.com/ecmwf/eccodes) — GRIB edition and message metadata.

### Recommended ingestion flow

1. Use the S3/object-storage API, list objects by product/time prefix and download only unseen objects.
2. Preserve the raw payload together with receive time, source URL/product identifier and checksum.
3. Decode native payloads with standards-aware tools such as ecCodes / wgrib2 / cfgrib.
4. Monitor data freshness, not just endpoint reachability, and configure an independent fallback for critical ingestion.

### Official/reference documentation

- [https://registry.opendata.aws/ecmwf-forecasts/](https://registry.opendata.aws/ecmwf-forecasts/)
- [https://github.com/f2re/weather_source/blob/main/docs/sources/grib2-archives.md](https://github.com/f2re/weather_source/blob/main/docs/sources/grib2-archives.md)

### Agent note

Authoritative record: `catalog/sources/grib2-archives.yaml` → `id: ecmwf-aws-forecast-archive`. Treat this Markdown as a generated view; never override the YAML record from prose.
