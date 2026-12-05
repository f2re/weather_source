# СЕАКЦ — архив сезонных прогнозов ПЛАВ и ГГО / NEACC seasonal PLAV and GGO forecast archive

> **Русская версия ниже является самостоятельной технической карточкой.** English reference follows after it.

`ru-neacc-plav-ggo-seasonal` · 🟡 **резервный/региональный / secondary** · неоперативный / non-operational · проверено / verified **2026-12-05**

---

## 🇷🇺 Русский

### Что это

Официально описанный архив глобальных сезонных аномалий и терцильных вероятностей; текущая загрузка файлов требует проверки.

**Поставщик:** North Eurasia Climate Centre / Roshydromet (SEAKC/NEACC)  
**Статус:** официальный источник; приоритет — **резервный/региональный**.  
**Категории:** Численные модели прогноза, Климат и архивы, archive, Российские модели и расчётные системы.  

### Что можно получить и когда использовать

Проверено описание, файл не получен. Один массив аномалий либо три массива вероятностей терцилей; широта с юга на север, долгота к востоку от 0 градусов. Бинарная запись не означает GRIB/NetCDF: до чтения уточнить тип чисел, порядок байт и пропуски. В приёмнике WIS2 не включён.

Эта карточка подходит для выбора источника по покрытию, оперативности, способу автоматизации и нативным форматам. Для критического приёма предпочтительны официальные машинные endpoints и сохранение исходного сообщения/файла.

### Операционные характеристики

| Параметр | Значение |
|---|---|
| Географическое покрытие | Global; published 144 x 73 point latitude-longitude fields |
| Периодичность/режим обновления | Seasonal/monthly products; latest available cycle not verified |
| Типичная задержка | Not established; direct page retrieval returned HTTP 503 during verification |
| Архив | Seasonal operational PLAV and GGO forecasts; exact start/end dates require file-level verification |
| Надёжность | `medium` |
| Удобство автоматизации | `medium` |
| Протоколы | `https` |
| Форматы | `binary-grid` |

### Доступ и ограничения

- **Уровень доступа:** условия доступа не проверены (`unverified`).
- **Авторизация:** Public description found; anonymous file download and any required registration not established.
- **Лицензия/условия:** Current download and redistribution conditions not established; consult the provider before automation.

### Точки доступа

| Endpoint | Протокол | Назначение | Health-check | URL |
|---|---|---|---:|---|
| Seasonal binary archive | `https` | archive-selection-interface | да | [открыть / open](https://seakc.meteoinfo.ru/ru/arkhiv-prognozov-v-binarnom-vide) |

### ПО, библиотеки и декодеры

- Специализированный клиент в каталоге пока не зафиксирован; использовать стандартный клиент протокола и декодер формата.

### Рекомендуемый алгоритм автоматического приёма

1. Подтвердить получение конкретного файла и условия использования у первичного поставщика; доступ к описанию не доказывает доступ к данным.
2. Установить формат, параметры декодирования и актуальность продукта по самому файлу.
3. После проверки обновить запись каталога; до этого не включать источник в автоматический оперативный приём.

### Официальная документация

- [https://seakc.meteoinfo.ru/ru/arkhiv-prognozov-v-binarnom-vide](https://seakc.meteoinfo.ru/ru/arkhiv-prognozov-v-binarnom-vide)
- [https://seakc.meteoinfo.ru/ru/modeli](https://seakc.meteoinfo.ru/ru/modeli)

### Для ИИ-агента

- Источник истины для этой карточки: `catalog/sources/russian-nwp.yaml` → `id: ru-neacc-plav-ggo-seasonal`.
- Для оперативного контура учитывать: `tier=secondary`, `operational=false`, `access.level=unverified`, `automation=medium`, `reliability=medium`.
- Не выводить доступность только из названия поставщика: проверять endpoint, права, формат, задержку и свежесть.

---

## 🇬🇧 English

### What it is

Officially described global seasonal anomaly and tercile-probability fields; current file access needs verification.

**Provider:** North Eurasia Climate Centre / Roshydromet (SEAKC/NEACC)  
**Status:** official; tier **secondary**.  
**Categories:** nwp, climate, archive, russian-models.  

### What it provides and when to use it

Documentation-only verification. One anomaly field or three ordered tercile-probability fields; latitude south to north, longitude eastward from 0 degrees. Binary storage is not proof of GRIB/NetCDF: byte order, numeric type and missing values must be established before decoding. Not enabled in the WIS2 receiver.

Use this record to select the feed by geographic coverage, latency, machine access, native formats and operational suitability.

### Operational characteristics

| Field | Value |
|---|---|
| Coverage | Global; published 144 x 73 point latitude-longitude fields |
| Update cadence | Seasonal/monthly products; latest available cycle not verified |
| Typical latency | Not established; direct page retrieval returned HTTP 503 during verification |
| Archive | Seasonal operational PLAV and GGO forecasts; exact start/end dates require file-level verification |
| Reliability | `medium` |
| Automation | `medium` |
| Protocols | `https` |
| Formats | `binary-grid` |

### Access and restrictions

- **Access level:** `unverified`.
- **Authentication:** Public description found; anonymous file download and any required registration not established.
- **Terms/licensing:** Current download and redistribution conditions not established; consult the provider before automation.

### Endpoints

| Endpoint | Protocol | Role | Health check | URL |
|---|---|---|---:|---|
| Seasonal binary archive | `https` | archive-selection-interface | yes | [открыть / open](https://seakc.meteoinfo.ru/ru/arkhiv-prognozov-v-binarnom-vide) |

### Software and decoders

- No dedicated client is recorded; use a standard protocol client plus a native-format decoder.

### Recommended ingestion flow

1. Verify an actual file retrieval and usage terms with the primary provider; access to documentation does not establish data access.
2. Establish the format, decoder parameters and product freshness from an actual payload.
3. Update the catalogue after verification; do not enable this source for automatic operational ingestion beforehand.

### Official/reference documentation

- [https://seakc.meteoinfo.ru/ru/arkhiv-prognozov-v-binarnom-vide](https://seakc.meteoinfo.ru/ru/arkhiv-prognozov-v-binarnom-vide)
- [https://seakc.meteoinfo.ru/ru/modeli](https://seakc.meteoinfo.ru/ru/modeli)

### Agent note

Authoritative record: `catalog/sources/russian-nwp.yaml` → `id: ru-neacc-plav-ggo-seasonal`. Treat this Markdown as a generated view; never override the YAML record from prose.
