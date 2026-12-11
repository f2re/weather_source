# MRMS — архив Iowa Environmental Mesonet / MRMS archive — Iowa Environmental Mesonet

> **Русская версия ниже является самостоятельной технической карточкой.** English reference follows after it.

`iem-mrms-grib2-archive` · 🟡 **резервный/региональный / secondary** · неоперативный / non-operational · проверено / verified **2026-12-11**

---

## 🇷🇺 Русский

### Что это

Архив MRMS; производные поля наблюдений. Формат: GRIB2.GZ (selected).

**Поставщик:** Iowa Environmental Mesonet  
**Статус:** неофициальный/агрегированный источник; приоритет — **резервный/региональный**.  
**Категории:** archive, Архивные GRIB2, Метеорологические радары, Осадки.  

### Что можно получить и когда использовать

Проверять фактические даты, редакцию GRIB и лицензию. Параметры доступа: catalog/grib2-access.json; запуск: examples/python/grib2_archive.py. Не подменять модель, сетку или класс данных.

Эта карточка подходит для выбора источника по покрытию, оперативности, способу автоматизации и нативным форматам. Для критического приёма предпочтительны официальные машинные endpoints и сохранение исходного сообщения/файла.

### Операционные характеристики

| Параметр | Значение |
|---|---|
| Географическое покрытие | North America |
| Периодичность/режим обновления | Dataset and archive dependent |
| Типичная задержка | Historical access; check provider release schedule |
| Архив | Selected products since October 2014; not all old products GRIB2. |
| Надёжность | `medium` |
| Удобство автоматизации | `medium` |
| Протоколы | `https` |
| Форматы | `GRIB2.GZ (selected)` |

### Доступ и ограничения

- **Уровень доступа:** открытый без регистрации (`open`).
- **Авторизация:** Anonymous HTTPS; verify product-specific rights.
- **Лицензия/условия:** Provider dataset terms and attribution apply; no blanket redistribution permission.

### Точки доступа

| Endpoint | Протокол | Назначение | Health-check | URL |
|---|---|---|---:|---|
| Archive catalogue / endpoint | `https` | Historical discovery or payload root; see catalog/grib2-access.json | нет | [открыть / open](https://mesonet.agron.iastate.edu/archive/mrms.php) |

### ПО, библиотеки и декодеры

- [ecCodes](https://github.com/ecmwf/eccodes) — GRIB edition and message metadata.
- **Быстрый выбор декодера по формату:** ecCodes / wgrib2 / cfgrib.

### Рекомендуемый алгоритм автоматического приёма

1. Забирать данные напрямую с официального HTTPS/FTP-файлового дерева, не парся HTML-визуализатор.
2. Сохранять исходный файл вместе с временем получения, URL/идентификатором продукта и контрольной суммой.
3. Декодировать нативный формат стандартными средствами: ecCodes / wgrib2 / cfgrib.
4. Контролировать не только доступность endpoint, но и свежесть данных; для критического контура держать независимый fallback.

### Официальная документация

- [https://mesonet.agron.iastate.edu/archive/mrms.php](https://mesonet.agron.iastate.edu/archive/mrms.php)
- [https://github.com/f2re/weather_source/blob/main/docs/sources/grib2-archives.md](https://github.com/f2re/weather_source/blob/main/docs/sources/grib2-archives.md)

### Для ИИ-агента

- Источник истины для этой карточки: `catalog/sources/grib2-archives.yaml` → `id: iem-mrms-grib2-archive`.
- Для оперативного контура учитывать: `tier=secondary`, `operational=false`, `access.level=open`, `automation=medium`, `reliability=medium`.
- Не выводить доступность только из названия поставщика: проверять endpoint, права, формат, задержку и свежесть.

---

## 🇬🇧 English

### What it is

MRMS historical observation derived; GRIB2.GZ (selected). Follow MTArchive links to UTC year/month/day and product. Verify edition; legacy Tile2 is not GRIB2.

**Provider:** Iowa Environmental Mesonet  
**Status:** non-official/aggregated; tier **secondary**.  
**Categories:** archive, grib2-archive, radar, precipitation.  

### What it provides and when to use it

Follow MTArchive links to UTC year/month/day and product. Verify edition; legacy Tile2 is not GRIB2. See catalog/grib2-access.json and examples/python/grib2_archive.py.

Use this record to select the feed by geographic coverage, latency, machine access, native formats and operational suitability.

### Operational characteristics

| Field | Value |
|---|---|
| Coverage | North America |
| Update cadence | Dataset and archive dependent |
| Typical latency | Historical access; check provider release schedule |
| Archive | Selected products since October 2014; not all old products GRIB2. |
| Reliability | `medium` |
| Automation | `medium` |
| Protocols | `https` |
| Formats | `GRIB2.GZ (selected)` |

### Access and restrictions

- **Access level:** `open`.
- **Authentication:** Anonymous HTTPS; verify product-specific rights.
- **Terms/licensing:** Provider dataset terms and attribution apply; no blanket redistribution permission.

### Endpoints

| Endpoint | Protocol | Role | Health check | URL |
|---|---|---|---:|---|
| Archive catalogue / endpoint | `https` | Historical discovery or payload root; see catalog/grib2-access.json | no | [открыть / open](https://mesonet.agron.iastate.edu/archive/mrms.php) |

### Software and decoders

- [ecCodes](https://github.com/ecmwf/eccodes) — GRIB edition and message metadata.

### Recommended ingestion flow

1. Fetch the official HTTPS/FTP file tree directly; do not scrape rendered product viewers.
2. Preserve the raw payload together with receive time, source URL/product identifier and checksum.
3. Decode native payloads with standards-aware tools such as ecCodes / wgrib2 / cfgrib.
4. Monitor data freshness, not just endpoint reachability, and configure an independent fallback for critical ingestion.

### Official/reference documentation

- [https://mesonet.agron.iastate.edu/archive/mrms.php](https://mesonet.agron.iastate.edu/archive/mrms.php)
- [https://github.com/f2re/weather_source/blob/main/docs/sources/grib2-archives.md](https://github.com/f2re/weather_source/blob/main/docs/sources/grib2-archives.md)

### Agent note

Authoritative record: `catalog/sources/grib2-archives.yaml` → `id: iem-mrms-grib2-archive`. Treat this Markdown as a generated view; never override the YAML record from prose.
