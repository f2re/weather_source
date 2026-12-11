# CanSIPS — архив ECCC/MSC / CanSIPS archive — ECCC/MSC

> **Русская версия ниже является самостоятельной технической карточкой.** English reference follows after it.

`eccc-cansips-hindcast` · 🟡 **резервный/региональный / secondary** · неоперативный / non-operational · проверено / verified **2026-12-11**

---

## 🇷🇺 Русский

### Что это

Архив CanSIPS; ретроспективные прогнозы. Формат: GRIB2.

**Поставщик:** ECCC/MSC  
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
| Архив | Hindcast years around 1990–2020 for documented version; issue availability varies. |
| Надёжность | `medium` |
| Удобство автоматизации | `medium` |
| Протоколы | `https` |
| Форматы | `GRIB2` |

### Доступ и ограничения

- **Уровень доступа:** открытый без регистрации (`open`).
- **Авторизация:** Anonymous HTTPS; verify product-specific rights.
- **Лицензия/условия:** Provider dataset terms and attribution apply; no blanket redistribution permission.

### Точки доступа

| Endpoint | Протокол | Назначение | Health-check | URL |
|---|---|---|---:|---|
| Archive catalogue / endpoint | `https` | Historical discovery or payload root; see catalog/grib2-access.json | нет | [открыть / open](https://dd.weather.gc.ca/today/model_cansips/100km/hindcast/) |

### ПО, библиотеки и декодеры

- [ecCodes](https://github.com/ecmwf/eccodes) — GRIB edition and message metadata.
- **Быстрый выбор декодера по формату:** ecCodes / wgrib2 / cfgrib.

### Рекомендуемый алгоритм автоматического приёма

1. Забирать данные напрямую с официального HTTPS/FTP-файлового дерева, не парся HTML-визуализатор.
2. Сохранять исходный файл вместе с временем получения, URL/идентификатором продукта и контрольной суммой.
3. Декодировать нативный формат стандартными средствами: ecCodes / wgrib2 / cfgrib.
4. Контролировать не только доступность endpoint, но и свежесть данных; для критического контура держать независимый fallback.

### Официальная документация

- [https://eccc-msc.github.io/open-data/msc-data/nwp_cansips/readme_cansips-datamart_en/](https://eccc-msc.github.io/open-data/msc-data/nwp_cansips/readme_cansips-datamart_en/)
- [https://github.com/f2re/weather_source/blob/main/docs/sources/grib2-archives.md](https://github.com/f2re/weather_source/blob/main/docs/sources/grib2-archives.md)

### Для ИИ-агента

- Источник истины для этой карточки: `catalog/sources/grib2-archives.yaml` → `id: eccc-cansips-hindcast`.
- Для оперативного контура учитывать: `tier=secondary`, `operational=false`, `access.level=open`, `automation=medium`, `reliability=medium`.
- Не выводить доступность только из названия поставщика: проверять endpoint, права, формат, задержку и свежесть.

---

## 🇬🇧 English

### What it is

CanSIPS historical hindcast; GRIB2. Directory year/month = issue cycle, not arbitrary hindcast year. Inspect GRIB reference/hindcast dates and monthly leads. GDC metadata does not prove old issues online.

**Provider:** ECCC/MSC  
**Status:** official; tier **secondary**.  
**Categories:** archive, grib2-archive, nwp, ensemble.  

### What it provides and when to use it

Directory year/month = issue cycle, not arbitrary hindcast year. Inspect GRIB reference/hindcast dates and monthly leads. GDC metadata does not prove old issues online. See catalog/grib2-access.json and examples/python/grib2_archive.py.

Use this record to select the feed by geographic coverage, latency, machine access, native formats and operational suitability.

### Operational characteristics

| Field | Value |
|---|---|
| Coverage | global |
| Update cadence | Dataset and archive dependent |
| Typical latency | Historical access; check provider release schedule |
| Archive | Hindcast years around 1990–2020 for documented version; issue availability varies. |
| Reliability | `medium` |
| Automation | `medium` |
| Protocols | `https` |
| Formats | `GRIB2` |

### Access and restrictions

- **Access level:** `open`.
- **Authentication:** Anonymous HTTPS; verify product-specific rights.
- **Terms/licensing:** Provider dataset terms and attribution apply; no blanket redistribution permission.

### Endpoints

| Endpoint | Protocol | Role | Health check | URL |
|---|---|---|---:|---|
| Archive catalogue / endpoint | `https` | Historical discovery or payload root; see catalog/grib2-access.json | no | [открыть / open](https://dd.weather.gc.ca/today/model_cansips/100km/hindcast/) |

### Software and decoders

- [ecCodes](https://github.com/ecmwf/eccodes) — GRIB edition and message metadata.

### Recommended ingestion flow

1. Fetch the official HTTPS/FTP file tree directly; do not scrape rendered product viewers.
2. Preserve the raw payload together with receive time, source URL/product identifier and checksum.
3. Decode native payloads with standards-aware tools such as ecCodes / wgrib2 / cfgrib.
4. Monitor data freshness, not just endpoint reachability, and configure an independent fallback for critical ingestion.

### Official/reference documentation

- [https://eccc-msc.github.io/open-data/msc-data/nwp_cansips/readme_cansips-datamart_en/](https://eccc-msc.github.io/open-data/msc-data/nwp_cansips/readme_cansips-datamart_en/)
- [https://github.com/f2re/weather_source/blob/main/docs/sources/grib2-archives.md](https://github.com/f2re/weather_source/blob/main/docs/sources/grib2-archives.md)

### Agent note

Authoritative record: `catalog/sources/grib2-archives.yaml` → `id: eccc-cansips-hindcast`. Treat this Markdown as a generated view; never override the YAML record from prose.
