# ICON-EU — архив dynamical.org / DWD / ICON-EU archive — dynamical.org / DWD

> **Русская версия ниже является самостоятельной технической карточкой.** English reference follows after it.

`dwd-icon-eu-grib-archive` · 🟡 **резервный/региональный / secondary** · неоперативный / non-operational · проверено / verified **2026-12-11**

---

## 🇷🇺 Русский

### Что это

Архив ICON-EU; оперативные прогнозы прошлых выпусков. Формат: GRIB2.BZ2.

**Поставщик:** dynamical.org / DWD  
**Статус:** неофициальный/агрегированный источник; приоритет — **резервный/региональный**.  
**Категории:** archive, Архивные GRIB2, Численные модели прогноза.  

### Что можно получить и когда использовать

Проверять фактические даты, редакцию GRIB и лицензию. Параметры доступа: catalog/grib2-access.json; запуск: examples/python/grib2_archive.py. Не подменять модель, сетку или класс данных.

Эта карточка подходит для выбора источника по покрытию, оперативности, способу автоматизации и нативным форматам. Для критического приёма предпочтительны официальные машинные endpoints и сохранение исходного сообщения/файла.

### Операционные характеристики

| Параметр | Значение |
|---|---|
| Географическое покрытие | Europe |
| Периодичность/режим обновления | Dataset and archive dependent |
| Типичная задержка | Historical access; check provider release schedule |
| Архив | Project published in 2025; determine first date by listing. |
| Надёжность | `medium` |
| Удобство автоматизации | `high` |
| Протоколы | `https` |
| Форматы | `GRIB2.BZ2` |

### Доступ и ограничения

- **Уровень доступа:** открытый без регистрации (`open`).
- **Авторизация:** Anonymous HTTPS; verify product-specific rights.
- **Лицензия/условия:** Provider dataset terms and attribution apply; no blanket redistribution permission.

### Точки доступа

| Endpoint | Протокол | Назначение | Health-check | URL |
|---|---|---|---:|---|
| Archive catalogue / endpoint | `https` | Historical discovery or payload root; see catalog/grib2-access.json | нет | [открыть / open](https://data.source.coop/dynamical/dwd-icon-grib/) |

### ПО, библиотеки и декодеры

- [ecCodes](https://github.com/ecmwf/eccodes) — GRIB edition and message metadata.
- **Быстрый выбор декодера по формату:** ecCodes / wgrib2 / cfgrib.

### Рекомендуемый алгоритм автоматического приёма

1. Забирать данные напрямую с официального HTTPS/FTP-файлового дерева, не парся HTML-визуализатор.
2. Сохранять исходный файл вместе с временем получения, URL/идентификатором продукта и контрольной суммой.
3. Декодировать нативный формат стандартными средствами: ecCodes / wgrib2 / cfgrib.
4. Контролировать не только доступность endpoint, но и свежесть данных; для критического контура держать независимый fallback.

### Официальная документация

- [https://source.coop/dynamical/dwd-icon-grib](https://source.coop/dynamical/dwd-icon-grib)
- [https://github.com/f2re/weather_source/blob/main/docs/sources/grib2-archives.md](https://github.com/f2re/weather_source/blob/main/docs/sources/grib2-archives.md)

### Для ИИ-агента

- Источник истины для этой карточки: `catalog/sources/grib2-archives.yaml` → `id: dwd-icon-eu-grib-archive`.
- Для оперативного контура учитывать: `tier=secondary`, `operational=false`, `access.level=open`, `automation=high`, `reliability=medium`.
- Не выводить доступность только из названия поставщика: проверять endpoint, права, формат, задержку и свежесть.

---

## 🇬🇧 English

### What it is

ICON-EU historical operational forecast; GRIB2.BZ2. Native bzip2 copies; separate pressure-level files absent. Model-level files require actual listing. Current run may be incomplete. DWD CC BY 4.0 attribution.

**Provider:** dynamical.org / DWD  
**Status:** non-official/aggregated; tier **secondary**.  
**Categories:** archive, grib2-archive, nwp.  

### What it provides and when to use it

Native bzip2 copies; separate pressure-level files absent. Model-level files require actual listing. Current run may be incomplete. DWD CC BY 4.0 attribution. See catalog/grib2-access.json and examples/python/grib2_archive.py.

Use this record to select the feed by geographic coverage, latency, machine access, native formats and operational suitability.

### Operational characteristics

| Field | Value |
|---|---|
| Coverage | Europe |
| Update cadence | Dataset and archive dependent |
| Typical latency | Historical access; check provider release schedule |
| Archive | Project published in 2025; determine first date by listing. |
| Reliability | `medium` |
| Automation | `high` |
| Protocols | `https` |
| Formats | `GRIB2.BZ2` |

### Access and restrictions

- **Access level:** `open`.
- **Authentication:** Anonymous HTTPS; verify product-specific rights.
- **Terms/licensing:** Provider dataset terms and attribution apply; no blanket redistribution permission.

### Endpoints

| Endpoint | Protocol | Role | Health check | URL |
|---|---|---|---:|---|
| Archive catalogue / endpoint | `https` | Historical discovery or payload root; see catalog/grib2-access.json | no | [открыть / open](https://data.source.coop/dynamical/dwd-icon-grib/) |

### Software and decoders

- [ecCodes](https://github.com/ecmwf/eccodes) — GRIB edition and message metadata.

### Recommended ingestion flow

1. Fetch the official HTTPS/FTP file tree directly; do not scrape rendered product viewers.
2. Preserve the raw payload together with receive time, source URL/product identifier and checksum.
3. Decode native payloads with standards-aware tools such as ecCodes / wgrib2 / cfgrib.
4. Monitor data freshness, not just endpoint reachability, and configure an independent fallback for critical ingestion.

### Official/reference documentation

- [https://source.coop/dynamical/dwd-icon-grib](https://source.coop/dynamical/dwd-icon-grib)
- [https://github.com/f2re/weather_source/blob/main/docs/sources/grib2-archives.md](https://github.com/f2re/weather_source/blob/main/docs/sources/grib2-archives.md)

### Agent note

Authoritative record: `catalog/sources/grib2-archives.yaml` → `id: dwd-icon-eu-grib-archive`. Treat this Markdown as a generated view; never override the YAML record from prose.
