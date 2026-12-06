# Электро-Л3 оригинальные файлы HRIT / Elektro-L3 original HRIT archive

> **Русская версия ниже является самостоятельной технической карточкой.** English reference follows after it.

`nolle-elektro-l3-hrit` · 🟡 **резервный/региональный / secondary** · оперативный / operational · проверено / verified **2026-12-06**

---

## 🇷🇺 Русский

### Что это

Независимый приём оригинальных xRIT-сегментов и калибровочных метаданных

**Поставщик:** Nolle Engineering / Elektro-L3 HRIT community array  
**Статус:** неофициальный/агрегированный источник; приоритет — **резервный/региональный**.  
**Категории:** Спутниковые данные, clouds, radiation.  

### Что можно получить и когда использовать

Метаданные 20261206T1212 проверены; ZIP и декодирование не испытаны. Канал 10 пуст. Опрос не чаще 5 минут.

Эта карточка подходит для выбора источника по покрытию, оперативности, способу автоматизации и нативным форматам. Для критического приёма предпочтительны официальные машинные endpoints и сохранение исходного сообщения/файла.

### Операционные характеристики

| Параметр | Значение |
|---|---|
| Географическое покрытие | Elektro-L3 disk; approximately 14.5 W in provider documentation; not all Russia |
| Периодичность/режим обновления | 3 hours; slots xx:12 UTC |
| Типичная задержка | minutes after reception per provider; actual latency varies |
| Архив | 30 days per provider |
| Надёжность | `medium` |
| Удобство автоматизации | `high` |
| Протоколы | `https`, `api` |
| Форматы | `HRIT`, `ZIP`, `JSON` |

### Доступ и ограничения

- **Уровень доступа:** открытый без регистрации (`open`).
- **Авторизация:** none.
- **Лицензия/условия:** Provider requests attribution; check terms before redistribution.

### Точки доступа

| Endpoint | Протокол | Назначение | Health-check | URL |
|---|---|---|---:|---|
| Latest product | `https` | metadata and freshness | да | [открыть / open](https://data.nolle.engineering/data/latest/products-latest.json) |
| Archive index | `https` | discovery | да | [открыть / open](https://data.nolle.engineering/data/latest/products.json) |

### ПО, библиотеки и декодеры

- [Satpy](https://github.com/pytroll/satpy) — electrol_hrit reader.
- [pyPublicDecompWT](https://pypi.org/project/pyPublicDecompWT/) — wavelet decompression.
- **Быстрый выбор декодера по формату:** requests + stdlib json.

### Рекомендуемый алгоритм автоматического приёма

1. Работать через официальный API с явными параметрами времени, области и продукта; соблюдать квоты и rate limit.
2. Сохранять исходный файл вместе с временем получения, URL/идентификатором продукта и контрольной суммой.
3. Декодировать нативный формат стандартными средствами: requests + stdlib json.
4. Контролировать не только доступность endpoint, но и свежесть данных; для критического контура держать независимый fallback.

### Официальная документация

- [https://gitlab.nolle.engineering/tools/elektro-hrit-data/-/raw/main/DATA_INTERFACE.md](https://gitlab.nolle.engineering/tools/elektro-hrit-data/-/raw/main/DATA_INTERFACE.md)
- [https://data.nolle.engineering/examples/fetch_hrit.py](https://data.nolle.engineering/examples/fetch_hrit.py)

### Для ИИ-агента

- Источник истины для этой карточки: `catalog/sources/elektro-l.yaml` → `id: nolle-elektro-l3-hrit`.
- Для оперативного контура учитывать: `tier=secondary`, `operational=true`, `access.level=open`, `automation=high`, `reliability=medium`.
- Не выводить доступность только из названия поставщика: проверять endpoint, права, формат, задержку и свежесть.

---

## 🇬🇧 English

### What it is

Community reception of original xRIT segments and calibration metadata

**Provider:** Nolle Engineering / Elektro-L3 HRIT community array  
**Status:** non-official/aggregated; tier **secondary**.  
**Categories:** satellite, clouds, radiation.  

### What it provides and when to use it

Metadata verified for 20261206T1212; binary ZIP and decode not tested. Channel 10 empty. Respect 5 minute polling limit.

Use this record to select the feed by geographic coverage, latency, machine access, native formats and operational suitability.

### Operational characteristics

| Field | Value |
|---|---|
| Coverage | Elektro-L3 disk; approximately 14.5 W in provider documentation; not all Russia |
| Update cadence | 3 hours; slots xx:12 UTC |
| Typical latency | minutes after reception per provider; actual latency varies |
| Archive | 30 days per provider |
| Reliability | `medium` |
| Automation | `high` |
| Protocols | `https`, `api` |
| Formats | `HRIT`, `ZIP`, `JSON` |

### Access and restrictions

- **Access level:** `open`.
- **Authentication:** none.
- **Terms/licensing:** Provider requests attribution; check terms before redistribution.

### Endpoints

| Endpoint | Protocol | Role | Health check | URL |
|---|---|---|---:|---|
| Latest product | `https` | metadata and freshness | yes | [открыть / open](https://data.nolle.engineering/data/latest/products-latest.json) |
| Archive index | `https` | discovery | yes | [открыть / open](https://data.nolle.engineering/data/latest/products.json) |

### Software and decoders

- [Satpy](https://github.com/pytroll/satpy) — electrol_hrit reader.
- [pyPublicDecompWT](https://pypi.org/project/pyPublicDecompWT/) — wavelet decompression.

### Recommended ingestion flow

1. Use the official API with explicit product/time/area parameters and respect quotas and rate limits.
2. Preserve the raw payload together with receive time, source URL/product identifier and checksum.
3. Decode native payloads with standards-aware tools such as requests + stdlib json.
4. Monitor data freshness, not just endpoint reachability, and configure an independent fallback for critical ingestion.

### Official/reference documentation

- [https://gitlab.nolle.engineering/tools/elektro-hrit-data/-/raw/main/DATA_INTERFACE.md](https://gitlab.nolle.engineering/tools/elektro-hrit-data/-/raw/main/DATA_INTERFACE.md)
- [https://data.nolle.engineering/examples/fetch_hrit.py](https://data.nolle.engineering/examples/fetch_hrit.py)

### Agent note

Authoritative record: `catalog/sources/elektro-l.yaml` → `id: nolle-elektro-l3-hrit`. Treat this Markdown as a generated view; never override the YAML record from prose.
