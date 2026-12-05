# Прежний экспорт полусферных прогнозов Гидрометцентра в GRIB / Legacy Hydrometcentre hemispheric GRIB export

> **Русская версия ниже является самостоятельной технической карточкой.** English reference follows after it.

`ru-hmc-legacy-grib` · 🟡 **резервный/региональный / secondary** · неоперативный / non-operational · проверено / verified **2026-12-05**

---

## 🇷🇺 Русский

### Что это

Официальная недельная матрица ссылок на GRIB северного и южного полушарий; актуальная модель и свежесть файлов не установлены.

**Поставщик:** Hydrometcentre of Russia / Roshydromet  
**Статус:** официальный источник; приоритет — **резервный/региональный**.  
**Категории:** Численные модели прогноза, Прогностические поля, archive, Российские модели и расчётные системы.  

### Что можно получить и когда использовать

Статус: legacy-unverified. Проверены страница и точный href, но не актуальный файл. Нельзя определять ПЛАВ по историческому описанию или расширению .bin. Автоматические профили приёмника этот маршрут не используют. Предпочтительны текущие точные наборы WIS2; адрес дня недели может содержать устаревший или перезаписанный файл.

Эта карточка подходит для выбора источника по покрытию, оперативности, способу автоматизации и нативным форматам. Для критического приёма предпочтительны официальные машинные endpoints и сохранение исходного сообщения/файла.

### Операционные характеристики

| Параметр | Значение |
|---|---|
| Географическое покрытие | Northern and southern hemispheres, as labelled by the source |
| Периодичность/режим обновления | Page advertises 00/12 UTC for each weekday; actual refresh not verified |
| Типичная задержка | Unknown until reference times are read from actual GRIB messages |
| Архив | Seven weekday slots are advertised; not a dated long-term archive |
| Надёжность | `low` |
| Удобство автоматизации | `medium` |
| Протоколы | `https`, `http` |
| Форматы | `GRIB` |

### Доступ и ограничения

- **Уровень доступа:** условия доступа не проверены (`unverified`).
- **Авторизация:** Official public index; direct file availability not confirmed.
- **Лицензия/условия:** Current file access, attribution and redistribution terms require producer confirmation.

### Точки доступа

| Endpoint | Протокол | Назначение | Health-check | URL |
|---|---|---|---:|---|
| Official GRIB link matrix | `https` | legacy-index | да | [открыть / open](https://meteoinfo.ru/export-data/1202-1246618396) |
| Saturday 00 UTC north example | `http` | legacy-unverified binary link; do not bulk-download for health checks | нет | [открыть / open](http://mcc.meteorf.ru/wmc/fc_n600.bin) |

### ПО, библиотеки и декодеры

- [ecCodes](https://github.com/ecmwf/eccodes) — Establish edition, centre, model identifiers and forecast freshness before use.
- **Быстрый выбор декодера по формату:** ecCodes / wgrib2 / cfgrib.

### Рекомендуемый алгоритм автоматического приёма

1. Подтвердить получение конкретного файла и условия использования у первичного поставщика; доступ к описанию не доказывает доступ к данным.
2. Установить формат, параметры декодирования и актуальность продукта по самому файлу.
3. После проверки обновить запись каталога; до этого не включать источник в автоматический оперативный приём.

### Официальная документация

- [https://meteoinfo.ru/export-data/1202-1246618396](https://meteoinfo.ru/export-data/1202-1246618396)

### Для ИИ-агента

- Источник истины для этой карточки: `catalog/sources/russian-nwp.yaml` → `id: ru-hmc-legacy-grib`.
- Для оперативного контура учитывать: `tier=secondary`, `operational=false`, `access.level=unverified`, `automation=medium`, `reliability=low`.
- Не выводить доступность только из названия поставщика: проверять endpoint, права, формат, задержку и свежесть.

---

## 🇬🇧 English

### What it is

Official weekly link matrix for northern/southern hemisphere GRIB files; current model identity and freshness are unverified.

**Provider:** Hydrometcentre of Russia / Roshydromet  
**Status:** official; tier **secondary**.  
**Categories:** nwp, forecast, archive, russian-models.  

### What it provides and when to use it

Status: legacy-unverified. The page and exact href are verified, not a current payload. Do not infer PLAV solely from historical descriptions or a .bin suffix. Excluded from automatic receiver profiles. Prefer exact current WIS2 datasets; a weekday URL may be stale or overwritten.

Use this record to select the feed by geographic coverage, latency, machine access, native formats and operational suitability.

### Operational characteristics

| Field | Value |
|---|---|
| Coverage | Northern and southern hemispheres, as labelled by the source |
| Update cadence | Page advertises 00/12 UTC for each weekday; actual refresh not verified |
| Typical latency | Unknown until reference times are read from actual GRIB messages |
| Archive | Seven weekday slots are advertised; not a dated long-term archive |
| Reliability | `low` |
| Automation | `medium` |
| Protocols | `https`, `http` |
| Formats | `GRIB` |

### Access and restrictions

- **Access level:** `unverified`.
- **Authentication:** Official public index; direct file availability not confirmed.
- **Terms/licensing:** Current file access, attribution and redistribution terms require producer confirmation.

### Endpoints

| Endpoint | Protocol | Role | Health check | URL |
|---|---|---|---:|---|
| Official GRIB link matrix | `https` | legacy-index | yes | [открыть / open](https://meteoinfo.ru/export-data/1202-1246618396) |
| Saturday 00 UTC north example | `http` | legacy-unverified binary link; do not bulk-download for health checks | no | [открыть / open](http://mcc.meteorf.ru/wmc/fc_n600.bin) |

### Software and decoders

- [ecCodes](https://github.com/ecmwf/eccodes) — Establish edition, centre, model identifiers and forecast freshness before use.

### Recommended ingestion flow

1. Verify an actual file retrieval and usage terms with the primary provider; access to documentation does not establish data access.
2. Establish the format, decoder parameters and product freshness from an actual payload.
3. Update the catalogue after verification; do not enable this source for automatic operational ingestion beforehand.

### Official/reference documentation

- [https://meteoinfo.ru/export-data/1202-1246618396](https://meteoinfo.ru/export-data/1202-1246618396)

### Agent note

Authoritative record: `catalog/sources/russian-nwp.yaml` → `id: ru-hmc-legacy-grib`. Treat this Markdown as a generated view; never override the YAML record from prose.
