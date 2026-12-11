# JMA GPV — архив JMA / DIAS / JMA GPV archive — JMA / DIAS

> **Русская версия ниже является самостоятельной технической карточкой.** English reference follows after it.

`jma-gpv-dias-archive` · 🟡 **резервный/региональный / secondary** · неоперативный / non-operational · проверено / verified **2026-12-11**

---

## 🇷🇺 Русский

### Что это

Архив JMA GPV; оперативные прогнозы прошлых выпусков. Формат: GRIB2 (verify early products).

**Поставщик:** JMA / DIAS  
**Статус:** официальный источник; приоритет — **резервный/региональный**.  
**Категории:** archive, Архивные GRIB2, Численные модели прогноза.  

### Что можно получить и когда использовать

Проверять фактические даты, редакцию GRIB и лицензию. Параметры доступа: catalog/grib2-access.json; запуск: examples/python/grib2_archive.py. Не подменять модель, сетку или класс данных.

Эта карточка подходит для выбора источника по покрытию, оперативности, способу автоматизации и нативным форматам. Для критического приёма предпочтительны официальные машинные endpoints и сохранение исходного сообщения/файла.

### Операционные характеристики

| Параметр | Значение |
|---|---|
| Географическое покрытие | global / Japan |
| Периодичность/режим обновления | Dataset and archive dependent |
| Типичная задержка | Historical access; check provider release schedule |
| Архив | Collection from July 2002; per-product GRIB2 dates differ. |
| Надёжность | `medium` |
| Удобство автоматизации | `medium` |
| Протоколы | `https` |
| Форматы | `GRIB2 (verify early products)` |

### Доступ и ограничения

- **Уровень доступа:** бесплатный после регистрации (`registration`).
- **Авторизация:** Provider account, accepted terms and credentials as applicable.
- **Лицензия/условия:** Provider dataset terms and attribution apply; no blanket redistribution permission.

### Точки доступа

| Endpoint | Протокол | Назначение | Health-check | URL |
|---|---|---|---:|---|
| Archive catalogue / endpoint | `https` | Historical discovery or payload root; see catalog/grib2-access.json | нет | [открыть / open](https://search.diasjp.net/en/dataset/GPV) |

### ПО, библиотеки и декодеры

- [ecCodes](https://github.com/ecmwf/eccodes) — GRIB edition and message metadata.
- **Быстрый выбор декодера по формату:** ecCodes / wgrib2 / cfgrib.

### Рекомендуемый алгоритм автоматического приёма

1. Забирать данные напрямую с официального HTTPS/FTP-файлового дерева, не парся HTML-визуализатор.
2. Сохранять исходный файл вместе с временем получения, URL/идентификатором продукта и контрольной суммой.
3. Декодировать нативный формат стандартными средствами: ecCodes / wgrib2 / cfgrib.
4. Контролировать не только доступность endpoint, но и свежесть данных; для критического контура держать независимый fallback.

### Официальная документация

- [https://search.diasjp.net/en/dataset/GPV](https://search.diasjp.net/en/dataset/GPV)
- [https://github.com/f2re/weather_source/blob/main/docs/sources/grib2-archives.md](https://github.com/f2re/weather_source/blob/main/docs/sources/grib2-archives.md)

### Для ИИ-агента

- Источник истины для этой карточки: `catalog/sources/grib2-archives.yaml` → `id: jma-gpv-dias-archive`.
- Для оперативного контура учитывать: `tier=secondary`, `operational=false`, `access.level=registration`, `automation=medium`, `reliability=medium`.
- Не выводить доступность только из названия поставщика: проверять endpoint, права, формат, задержку и свежесть.

---

## 🇬🇧 English

### What it is

JMA GPV historical operational forecast; GRIB2 (verify early products). DIAS account and dataset licence; select model/date/product in download system. Follow actual returned URLs, not guessed names. Check early files and use terms.

**Provider:** JMA / DIAS  
**Status:** official; tier **secondary**.  
**Categories:** archive, grib2-archive, nwp.  

### What it provides and when to use it

DIAS account and dataset licence; select model/date/product in download system. Follow actual returned URLs, not guessed names. Check early files and use terms. See catalog/grib2-access.json and examples/python/grib2_archive.py.

Use this record to select the feed by geographic coverage, latency, machine access, native formats and operational suitability.

### Operational characteristics

| Field | Value |
|---|---|
| Coverage | global / Japan |
| Update cadence | Dataset and archive dependent |
| Typical latency | Historical access; check provider release schedule |
| Archive | Collection from July 2002; per-product GRIB2 dates differ. |
| Reliability | `medium` |
| Automation | `medium` |
| Protocols | `https` |
| Formats | `GRIB2 (verify early products)` |

### Access and restrictions

- **Access level:** `registration`.
- **Authentication:** Provider account, accepted terms and credentials as applicable.
- **Terms/licensing:** Provider dataset terms and attribution apply; no blanket redistribution permission.

### Endpoints

| Endpoint | Protocol | Role | Health check | URL |
|---|---|---|---:|---|
| Archive catalogue / endpoint | `https` | Historical discovery or payload root; see catalog/grib2-access.json | no | [открыть / open](https://search.diasjp.net/en/dataset/GPV) |

### Software and decoders

- [ecCodes](https://github.com/ecmwf/eccodes) — GRIB edition and message metadata.

### Recommended ingestion flow

1. Fetch the official HTTPS/FTP file tree directly; do not scrape rendered product viewers.
2. Preserve the raw payload together with receive time, source URL/product identifier and checksum.
3. Decode native payloads with standards-aware tools such as ecCodes / wgrib2 / cfgrib.
4. Monitor data freshness, not just endpoint reachability, and configure an independent fallback for critical ingestion.

### Official/reference documentation

- [https://search.diasjp.net/en/dataset/GPV](https://search.diasjp.net/en/dataset/GPV)
- [https://github.com/f2re/weather_source/blob/main/docs/sources/grib2-archives.md](https://github.com/f2re/weather_source/blob/main/docs/sources/grib2-archives.md)

### Agent note

Authoritative record: `catalog/sources/grib2-archives.yaml` → `id: jma-gpv-dias-archive`. Treat this Markdown as a generated view; never override the YAML record from prose.
