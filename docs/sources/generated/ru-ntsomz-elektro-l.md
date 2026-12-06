# Электро-Л FTP НЦ ОМЗ и Федеральный фонд ДЗЗ / Elektro-L candidate FTP and official ERS Fund

> **Русская версия ниже является самостоятельной технической карточкой.** English reference follows after it.

`ru-ntsomz-elektro-l` · 🔵 **специализированный / specialized** · неоперативный / non-operational · проверено / verified **2026-12-06**

---

## 🇷🇺 Русский

### Что это

Кандидат FTP и документированная инфраструктура L1; открытый доступ к исходным данным не подтверждён

**Поставщик:** NTSOMZ / Roscosmos  
**Статус:** официальный источник; приоритет — **специализированный**.  
**Категории:** Спутниковые данные, clouds, radiation.  

### Что можно получить и когда использовать

Метаданные STAC подтверждены; FTP и доступ к УФД L1 не проверены. L3BT9 не raw и может содержать палитру.

Эта карточка подходит для выбора источника по покрытию, оперативности, способу автоматизации и нативным форматам. Для критического приёма предпочтительны официальные машинные endpoints и сохранение исходного сообщения/файла.

### Операционные характеристики

| Параметр | Значение |
|---|---|
| Географическое покрытие | Elektro-L and Arktika-M; coverage depends on satellite and product |
| Периодичность/режим обновления | raw feed not verified |
| Типичная задержка | unknown for raw products |
| Архив | official fund; depth and access for L1 not verified |
| Надёжность | `low` |
| Удобство автоматизации | `low` |
| Протоколы | `ftp`, `https`, `s3`, `api` |
| Форматы | `UFD L1.0`, `L1.5`, `GeoTIFF`, `NetCDF`, `Zarr` |

### Доступ и ограничения

- **Уровень доступа:** ограниченный доступ (`restricted`).
- **Авторизация:** FTP candidate published electro/electro; official S3 access to L1 requires confirmation.
- **Лицензия/условия:** Confirm authorization and data terms with provider.

### Точки доступа

| Endpoint | Протокол | Назначение | Health-check | URL |
|---|---|---|---:|---|
| Candidate FTP | `ftp` | unverified FTP root | нет | `ftp://ntsomz.gptl.ru:2121/` |
| ERS Fund portal | `https` | portal | да | [открыть / open](https://next.gptl.ru) |
| Open STAC collections | `https` | derived products catalogue | да | [открыть / open](https://api.gptl.ru/stac/api/v1/catalogs/roscosmos-opendata/collections) |
| Object storage | `https` | documented storage; raw object paths unknown | нет | [открыть / open](https://s3.gptl.ru) |

### ПО, библиотеки и декодеры

- [GDAL](https://gdal.org/) — inspect GeoTIFF numeric type and scale.
- [Satpy](https://github.com/pytroll/satpy) — HRIT reader if available.
- **Быстрый выбор декодера по формату:** GDAL / rasterio, xarray / netCDF4.

### Рекомендуемый алгоритм автоматического приёма

1. Использовать S3/object-storage API: листинг по префиксу продукта и времени, затем скачивание только новых объектов.
2. Сохранять исходный файл вместе с временем получения, URL/идентификатором продукта и контрольной суммой.
3. Декодировать нативный формат стандартными средствами: GDAL / rasterio, xarray / netCDF4.
4. Контролировать не только доступность endpoint, но и свежесть данных; для критического контура держать независимый fallback.

### Официальная документация

- [https://s3.gptl.ru/geoportal-public/user-guide/v0.1/index.html](https://s3.gptl.ru/geoportal-public/user-guide/v0.1/index.html)
- [https://s3.gptl.ru/geoportal-public/pro-guide/v1/index.html](https://s3.gptl.ru/geoportal-public/pro-guide/v1/index.html)
- [https://blog.metislair.com/docs/Radio/L%20band%20weather%20satellite%20reception%20guide.html](https://blog.metislair.com/docs/Radio/L%20band%20weather%20satellite%20reception%20guide.html)

### Для ИИ-агента

- Источник истины для этой карточки: `catalog/sources/elektro-l.yaml` → `id: ru-ntsomz-elektro-l`.
- Для оперативного контура учитывать: `tier=specialized`, `operational=false`, `access.level=restricted`, `automation=low`, `reliability=low`.
- Не выводить доступность только из названия поставщика: проверять endpoint, права, формат, задержку и свежесть.

---

## 🇬🇧 English

### What it is

Candidate FTP and documented official L1 data infrastructure; open raw access unverified

**Provider:** NTSOMZ / Roscosmos  
**Status:** official; tier **specialized**.  
**Categories:** satellite, clouds, radiation.  

### What it provides and when to use it

STAC metadata confirmed; FTP and UFD L1 access unverified. L3BT9 is not raw and may use a palette.

Use this record to select the feed by geographic coverage, latency, machine access, native formats and operational suitability.

### Operational characteristics

| Field | Value |
|---|---|
| Coverage | Elektro-L and Arktika-M; coverage depends on satellite and product |
| Update cadence | raw feed not verified |
| Typical latency | unknown for raw products |
| Archive | official fund; depth and access for L1 not verified |
| Reliability | `low` |
| Automation | `low` |
| Protocols | `ftp`, `https`, `s3`, `api` |
| Formats | `UFD L1.0`, `L1.5`, `GeoTIFF`, `NetCDF`, `Zarr` |

### Access and restrictions

- **Access level:** `restricted`.
- **Authentication:** FTP candidate published electro/electro; official S3 access to L1 requires confirmation.
- **Terms/licensing:** Confirm authorization and data terms with provider.

### Endpoints

| Endpoint | Protocol | Role | Health check | URL |
|---|---|---|---:|---|
| Candidate FTP | `ftp` | unverified FTP root | no | `ftp://ntsomz.gptl.ru:2121/` |
| ERS Fund portal | `https` | portal | yes | [открыть / open](https://next.gptl.ru) |
| Open STAC collections | `https` | derived products catalogue | yes | [открыть / open](https://api.gptl.ru/stac/api/v1/catalogs/roscosmos-opendata/collections) |
| Object storage | `https` | documented storage; raw object paths unknown | no | [открыть / open](https://s3.gptl.ru) |

### Software and decoders

- [GDAL](https://gdal.org/) — inspect GeoTIFF numeric type and scale.
- [Satpy](https://github.com/pytroll/satpy) — HRIT reader if available.

### Recommended ingestion flow

1. Use the S3/object-storage API, list objects by product/time prefix and download only unseen objects.
2. Preserve the raw payload together with receive time, source URL/product identifier and checksum.
3. Decode native payloads with standards-aware tools such as GDAL / rasterio, xarray / netCDF4.
4. Monitor data freshness, not just endpoint reachability, and configure an independent fallback for critical ingestion.

### Official/reference documentation

- [https://s3.gptl.ru/geoportal-public/user-guide/v0.1/index.html](https://s3.gptl.ru/geoportal-public/user-guide/v0.1/index.html)
- [https://s3.gptl.ru/geoportal-public/pro-guide/v1/index.html](https://s3.gptl.ru/geoportal-public/pro-guide/v1/index.html)
- [https://blog.metislair.com/docs/Radio/L%20band%20weather%20satellite%20reception%20guide.html](https://blog.metislair.com/docs/Radio/L%20band%20weather%20satellite%20reception%20guide.html)

### Agent note

Authoritative record: `catalog/sources/elektro-l.yaml` → `id: ru-ntsomz-elektro-l`. Treat this Markdown as a generated view; never override the YAML record from prose.
