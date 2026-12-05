# СЕАКЦ — сезонные рефоркасты и десятилетние прогнозы ИВМ РАН / NEACC INM seasonal hindcasts and decadal forecasts

> **Русская версия ниже является самостоятельной технической карточкой.** English reference follows after it.

`ru-neacc-inm-hindcasts` · 🟡 **резервный/региональный / secondary** · неоперативный / non-operational · проверено / verified **2026-12-05**

---

## 🇷🇺 Русский

### Что это

Официально описанные архивы глобальных полей российской климатической модели ИВМ РАН в текстовой записи.

**Поставщик:** Institute of Numerical Mathematics RAS / North Eurasia Climate Centre  
**Статус:** официальный источник; приоритет — **резервный/региональный**.  
**Категории:** Климат и архивы, archive, Российские модели и расчётные системы.  

### Что можно получить и когда использовать

Проверено описание; поле не скачано. Сезонная страница описывает аномалии, сложенные с климатом ERA5, десятилетняя — поля аномалий. Эти эксперименты отличаются от оперативных ПЛАВ/ICON-Ru.

Эта карточка подходит для выбора источника по покрытию, оперативности, способу автоматизации и нативным форматам. Для критического приёма предпочтительны официальные машинные endpoints и сохранение исходного сообщения/файла.

### Операционные характеристики

| Параметр | Значение |
|---|---|
| Географическое покрытие | Global; archive pages describe 144 x 73 point fields |
| Периодичность/режим обновления | Hindcast/decadal collections, not a synoptic forecast feed |
| Типичная задержка | Not applicable to the historical experiments; current retrieval unverified |
| Архив | Seasonal retrospective and decadal forecast collections; exact available experiment dates unverified |
| Надёжность | `medium` |
| Удобство автоматизации | `medium` |
| Протоколы | `https` |
| Форматы | `text-grid` |

### Доступ и ограничения

- **Уровень доступа:** условия доступа не проверены (`unverified`).
- **Авторизация:** Public archive descriptions; file-download authorization not established.
- **Лицензия/условия:** Provider terms require verification before data redistribution.

### Точки доступа

| Endpoint | Протокол | Назначение | Health-check | URL |
|---|---|---|---:|---|
| INM seasonal hindcasts | `https` | archive-selection-interface | да | [открыть / open](https://seakc.meteoinfo.ru/ru/arkhiv-sezonnykh-retrospektivnykh-prognozov-ivm) |
| INM decadal forecasts | `https` | archive-selection-interface | да | [открыть / open](https://seakc.meteoinfo.ru/ru/arkhiv-desyatiletnikh-prognozov-po-modeli-ivm) |

### ПО, библиотеки и декодеры

- Специализированный клиент в каталоге пока не зафиксирован; использовать стандартный клиент протокола и декодер формата.

### Рекомендуемый алгоритм автоматического приёма

1. Подтвердить получение конкретного файла и условия использования у первичного поставщика; доступ к описанию не доказывает доступ к данным.
2. Установить формат, параметры декодирования и актуальность продукта по самому файлу.
3. После проверки обновить запись каталога; до этого не включать источник в автоматический оперативный приём.

### Официальная документация

- [https://seakc.meteoinfo.ru/ru/arkhiv-sezonnykh-retrospektivnykh-prognozov-ivm](https://seakc.meteoinfo.ru/ru/arkhiv-sezonnykh-retrospektivnykh-prognozov-ivm)
- [https://seakc.meteoinfo.ru/ru/arkhiv-desyatiletnikh-prognozov-po-modeli-ivm](https://seakc.meteoinfo.ru/ru/arkhiv-desyatiletnikh-prognozov-po-modeli-ivm)

### Для ИИ-агента

- Источник истины для этой карточки: `catalog/sources/russian-nwp.yaml` → `id: ru-neacc-inm-hindcasts`.
- Для оперативного контура учитывать: `tier=secondary`, `operational=false`, `access.level=unverified`, `automation=medium`, `reliability=medium`.
- Не выводить доступность только из названия поставщика: проверять endpoint, права, формат, задержку и свежесть.

---

## 🇬🇧 English

### What it is

Official descriptions of Russian INM global climate-model fields in text-grid archives.

**Provider:** Institute of Numerical Mathematics RAS / North Eurasia Climate Centre  
**Status:** official; tier **secondary**.  
**Categories:** climate, archive, russian-models.  

### What it provides and when to use it

Documentation-only verification; no downloaded field. Seasonal page describes anomalies combined with ERA5 climatology; decadal page describes anomaly fields. Do not conflate these experiments with operational PLAV/ICON-Ru.

Use this record to select the feed by geographic coverage, latency, machine access, native formats and operational suitability.

### Operational characteristics

| Field | Value |
|---|---|
| Coverage | Global; archive pages describe 144 x 73 point fields |
| Update cadence | Hindcast/decadal collections, not a synoptic forecast feed |
| Typical latency | Not applicable to the historical experiments; current retrieval unverified |
| Archive | Seasonal retrospective and decadal forecast collections; exact available experiment dates unverified |
| Reliability | `medium` |
| Automation | `medium` |
| Protocols | `https` |
| Formats | `text-grid` |

### Access and restrictions

- **Access level:** `unverified`.
- **Authentication:** Public archive descriptions; file-download authorization not established.
- **Terms/licensing:** Provider terms require verification before data redistribution.

### Endpoints

| Endpoint | Protocol | Role | Health check | URL |
|---|---|---|---:|---|
| INM seasonal hindcasts | `https` | archive-selection-interface | yes | [открыть / open](https://seakc.meteoinfo.ru/ru/arkhiv-sezonnykh-retrospektivnykh-prognozov-ivm) |
| INM decadal forecasts | `https` | archive-selection-interface | yes | [открыть / open](https://seakc.meteoinfo.ru/ru/arkhiv-desyatiletnikh-prognozov-po-modeli-ivm) |

### Software and decoders

- No dedicated client is recorded; use a standard protocol client plus a native-format decoder.

### Recommended ingestion flow

1. Verify an actual file retrieval and usage terms with the primary provider; access to documentation does not establish data access.
2. Establish the format, decoder parameters and product freshness from an actual payload.
3. Update the catalogue after verification; do not enable this source for automatic operational ingestion beforehand.

### Official/reference documentation

- [https://seakc.meteoinfo.ru/ru/arkhiv-sezonnykh-retrospektivnykh-prognozov-ivm](https://seakc.meteoinfo.ru/ru/arkhiv-sezonnykh-retrospektivnykh-prognozov-ivm)
- [https://seakc.meteoinfo.ru/ru/arkhiv-desyatiletnikh-prognozov-po-modeli-ivm](https://seakc.meteoinfo.ru/ru/arkhiv-desyatiletnikh-prognozov-po-modeli-ivm)

### Agent note

Authoritative record: `catalog/sources/russian-nwp.yaml` → `id: ru-neacc-inm-hindcasts`. Treat this Markdown as a generated view; never override the YAML record from prose.
