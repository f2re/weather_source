# Архив внутрисезонных прогнозов и рефоркастов ПЛАВ HMCR в ECDS / HMCR SL-AV subseasonal forecasts and reforecasts in ECDS

> **Русская версия ниже является самостоятельной технической карточкой.** English reference follows after it.

`ru-hmcr-s2s-ecds` · 🟡 **резервный/региональный / secondary** · оперативный / operational · проверено / verified **2026-12-05**

---

## 🇷🇺 Русский

### Что это

Российская продукция HMCR/RUMS в S2S: прогнозы с задержкой открытого доступа и ретроспективные прогнозы в GRIB2.

**Поставщик:** Hydrometcentre of Russia (HMCR/RUMS), distributed by ECMWF  
**Статус:** официальный источник; приоритет — **резервный/региональный**.  
**Категории:** Численные модели прогноза, Ансамблевые прогнозы, archive, Климат и архивы, Российские модели и расчётные системы.  

### Что можно получить и когда использовать

Выбирать центр HMCR/RUMS, origin rums в запросах MARS-формата; один фильтр S2S включает зарубежные модели. Прежний Web API для S2S закрыт 27.05.2026: использовать ECDS/CDS API. Загрузка с пользовательским токеном в этой проверке не выполнялась. Это отдельная внутрисезонная система, а не зеркало среднесрочных полей WIS2. TIGGE проверен и не заявляется источником российских моделей.

Эта карточка подходит для выбора источника по покрытию, оперативности, способу автоматизации и нативным форматам. Для критического приёма предпочтительны официальные машинные endpoints и сохранение исходного сообщения/файла.

### Операционные характеристики

| Параметр | Значение |
|---|---|
| Географическое покрытие | Global; archived atmospheric grid 1.5 x 1.5 degrees |
| Периодичность/режим обновления | HMCR weekly Thursday cycles; currently up to 46 days, 40 perturbed members plus control |
| Типичная задержка | 48-hour public-access delay for HMCR, per current S2S model table |
| Архив | S2S real-time forecasts since 2015 depending on centre; current HMCR reforecast period 1991-2020; configurations vary historically |
| Надёжность | `high` |
| Удобство автоматизации | `high` |
| Протоколы | `https`, `api` |
| Форматы | `GRIB2` |

### Доступ и ограничения

- **Уровень доступа:** бесплатный после регистрации (`registration`).
- **Авторизация:** ECMWF account, accepted ECDS/S2S terms and personal CDS API token.
- **Лицензия/условия:** HMCR listed as CC BY 4.0 in the model table; accept and retain the actual current ECDS S2S licence.

### Точки доступа

| Endpoint | Протокол | Назначение | Health-check | URL |
|---|---|---|---:|---|
| ECDS S2S forecasts | `https` | catalogue-and-request-builder | да | [открыть / open](https://ecds.ecmwf.int/datasets/s2s-forecasts) |
| ECDS S2S reforecasts | `https` | archive-and-request-builder | да | [открыть / open](https://ecds.ecmwf.int/datasets/s2s-reforecasts) |

### ПО, библиотеки и декодеры

- [cdsapi](https://github.com/ecmwf/cdsapi) — Current ECDS API client; generate dataset request in the ECDS form.
- [ecCodes](https://github.com/ecmwf/eccodes) — GRIB2 decoder.
- **Быстрый выбор декодера по формату:** ecCodes / wgrib2 / cfgrib.

### Рекомендуемый алгоритм автоматического приёма

1. Работать через официальный API с явными параметрами времени, области и продукта; соблюдать квоты и rate limit.
2. Сохранять исходный файл вместе с временем получения, URL/идентификатором продукта и контрольной суммой.
3. Декодировать нативный формат стандартными средствами: ecCodes / wgrib2 / cfgrib.
4. Контролировать не только доступность endpoint, но и свежесть данных; для критического контура держать независимый fallback.

### Официальная документация

- [https://confluence.ecmwf.int/spaces/S2S/pages/40796876/Models](https://confluence.ecmwf.int/spaces/S2S/pages/40796876/Models)
- [https://confluence.ecmwf.int/spaces/S2S/pages/48107650/HMCR+Model](https://confluence.ecmwf.int/spaces/S2S/pages/48107650/HMCR+Model)
- [https://confluence.ecmwf.int/spaces/DAC/pages/462894687/User+guide+for+migration+of+S2S+and+TIGGE+to+ECDS](https://confluence.ecmwf.int/spaces/DAC/pages/462894687/User+guide+for+migration+of+S2S+and+TIGGE+to+ECDS)
- [https://meteoinfo.ru/en/global-subseasonal-forecasts](https://meteoinfo.ru/en/global-subseasonal-forecasts)

### Для ИИ-агента

- Источник истины для этой карточки: `catalog/sources/russian-nwp.yaml` → `id: ru-hmcr-s2s-ecds`.
- Для оперативного контура учитывать: `tier=secondary`, `operational=true`, `access.level=registration`, `automation=high`, `reliability=high`.
- Не выводить доступность только из названия поставщика: проверять endpoint, права, формат, задержку и свежесть.

---

## 🇬🇧 English

### What it is

Russian HMCR/RUMS contribution to S2S, with delayed forecasts and historical reforecasts in GRIB2.

**Provider:** Hydrometcentre of Russia (HMCR/RUMS), distributed by ECMWF  
**Status:** official; tier **secondary**.  
**Categories:** nwp, ensemble, archive, climate, russian-models.  

### What it provides and when to use it

Select the HMCR/RUMS centre, origin rums in MARS-style requests; choosing S2S alone includes foreign models. Public Web API retired for S2S on 2026-05-27: use ECDS/CDS API. No token-backed file download was performed in this verification. This is a separate subseasonal system, not a mirror of current medium-range WIS2 fields. TIGGE was checked and is not claimed as a Russian-model source.

Use this record to select the feed by geographic coverage, latency, machine access, native formats and operational suitability.

### Operational characteristics

| Field | Value |
|---|---|
| Coverage | Global; archived atmospheric grid 1.5 x 1.5 degrees |
| Update cadence | HMCR weekly Thursday cycles; currently up to 46 days, 40 perturbed members plus control |
| Typical latency | 48-hour public-access delay for HMCR, per current S2S model table |
| Archive | S2S real-time forecasts since 2015 depending on centre; current HMCR reforecast period 1991-2020; configurations vary historically |
| Reliability | `high` |
| Automation | `high` |
| Protocols | `https`, `api` |
| Formats | `GRIB2` |

### Access and restrictions

- **Access level:** `registration`.
- **Authentication:** ECMWF account, accepted ECDS/S2S terms and personal CDS API token.
- **Terms/licensing:** HMCR listed as CC BY 4.0 in the model table; accept and retain the actual current ECDS S2S licence.

### Endpoints

| Endpoint | Protocol | Role | Health check | URL |
|---|---|---|---:|---|
| ECDS S2S forecasts | `https` | catalogue-and-request-builder | yes | [открыть / open](https://ecds.ecmwf.int/datasets/s2s-forecasts) |
| ECDS S2S reforecasts | `https` | archive-and-request-builder | yes | [открыть / open](https://ecds.ecmwf.int/datasets/s2s-reforecasts) |

### Software and decoders

- [cdsapi](https://github.com/ecmwf/cdsapi) — Current ECDS API client; generate dataset request in the ECDS form.
- [ecCodes](https://github.com/ecmwf/eccodes) — GRIB2 decoder.

### Recommended ingestion flow

1. Use the official API with explicit product/time/area parameters and respect quotas and rate limits.
2. Preserve the raw payload together with receive time, source URL/product identifier and checksum.
3. Decode native payloads with standards-aware tools such as ecCodes / wgrib2 / cfgrib.
4. Monitor data freshness, not just endpoint reachability, and configure an independent fallback for critical ingestion.

### Official/reference documentation

- [https://confluence.ecmwf.int/spaces/S2S/pages/40796876/Models](https://confluence.ecmwf.int/spaces/S2S/pages/40796876/Models)
- [https://confluence.ecmwf.int/spaces/S2S/pages/48107650/HMCR+Model](https://confluence.ecmwf.int/spaces/S2S/pages/48107650/HMCR+Model)
- [https://confluence.ecmwf.int/spaces/DAC/pages/462894687/User+guide+for+migration+of+S2S+and+TIGGE+to+ECDS](https://confluence.ecmwf.int/spaces/DAC/pages/462894687/User+guide+for+migration+of+S2S+and+TIGGE+to+ECDS)
- [https://meteoinfo.ru/en/global-subseasonal-forecasts](https://meteoinfo.ru/en/global-subseasonal-forecasts)

### Agent note

Authoritative record: `catalog/sources/russian-nwp.yaml` → `id: ru-hmcr-s2s-ecds`. Treat this Markdown as a generated view; never override the YAML record from prose.
