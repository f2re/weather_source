# 🌦️ Source catalogue / Каталог источников

**71 источников / sources** · catalogue v1 · reviewed 2026-12-11

- 🇷🇺 **[Полный русский каталог](index.ru.md)** — описание каждого источника на русском, доступ, протоколы, форматы и практический приём.
- 🇬🇧 **[Full English catalogue](index.en.md)** — complete English index and the same technical records.
- 🤖 **[`catalog/sources.json`](https://github.com/f2re/weather_source/blob/main/catalog/sources.json)** — complete flattened machine-readable catalogue.
- 🤖 **[`catalog/sources.ndjson`](https://github.com/f2re/weather_source/blob/main/catalog/sources.ndjson)** — one source per line for RAG/streaming ingestion.
- 🧭 **[`catalog/agent-index.json`](https://github.com/f2re/weather_source/blob/main/catalog/agent-index.json)** — compact selection index for agents.
- 🧠 **[`llms.txt`](https://github.com/f2re/weather_source/blob/main/llms.txt)** — repository entry point for LLM/agent tooling.

- [Архивы GRIB2 / Historical GRIB2](grib2-archives.md) — access registry and executable Python tools.

## Приоритеты / Tiers

| Tier | Количество | Назначение |
|---|---:|---|
| 🟢 primary | 25 | Основной официальный канал для автоматического/оперативного приёма |
| 🟡 secondary | 26 | Резерв, региональная альтернатива или архив |
| 🔵 specialized | 14 | Специализированные измерения/продукты |
| ⚪ aggregator | 6 | Удобный агрегатор, но не единственный источник критической системы |

## Категории / Categories

- [Численные модели прогноза / `nwp`](categories/nwp.md) — **33**
- [Наземные наблюдения / `surface`](categories/surface.md) — **28**
- [archive / `archive`](categories/archive.md) — **26**
- [Аэрология и верхняя атмосфера / `upper-air`](categories/upper-air.md) — **24**
- [Метеорологические радары / `radar`](categories/radar.md) — **17**
- [Архивные GRIB2 / `grib2-archive`](categories/grib2-archive.md) — **16**
- [Климат и архивы / `climate`](categories/climate.md) — **13**
- [Спутниковые данные / `satellite`](categories/satellite.md) — **13**
- [Ансамблевые прогнозы / `ensemble`](categories/ensemble.md) — **8**
- [Осадки / `precipitation`](categories/precipitation.md) — **7**
- [Морские наблюдения / `marine`](categories/marine.md) — **6**
- [Авиационные наблюдения / `aircraft`](categories/aircraft.md) — **5**
- [clouds / `clouds`](categories/clouds.md) — **5**
- [Океанографические данные / `ocean`](categories/ocean.md) — **4**
- [aviation / `aviation`](categories/aviation.md) — **3**
- [Грозопеленгация и молнии / `lightning`](categories/lightning.md) — **3**
- [radiation / `radiation`](categories/radiation.md) — **3**
- [reference / `reference`](categories/reference.md) — **3**
- [analysis / `analysis`](categories/analysis.md) — **2**
- [profiler / `profiler`](categories/profiler.md) — **2**
- [Реанализ / `reanalysis`](categories/reanalysis.md) — **2**
- [severe-weather / `severe-weather`](categories/severe-weather.md) — **2**
- [waves / `waves`](categories/waves.md) — **2**
- [aerosol / `aerosol`](categories/aerosol.md) — **1**
- [air-quality / `air-quality`](categories/air-quality.md) — **1**
- [API и агрегаторы / `api`](categories/api.md) — **1**
- [assimilation / `assimilation`](categories/assimilation.md) — **1**
- [fire / `fire`](categories/fire.md) — **1**
- [GNSS radio occultation / `gnss-ro`](categories/gnss-ro.md) — **1**
- [hydrology / `hydrology`](categories/hydrology.md) — **1**
- [Метаданные / `metadata`](categories/metadata.md) — **1**
- [ozone / `ozone`](categories/ozone.md) — **1**
- [Профайлеры / `profilers`](categories/profilers.md) — **1**
- [profiling / `profiling`](categories/profiling.md) — **1**
- [research / `research`](categories/research.md) — **1**
- [upper-ocean / `upper-ocean`](categories/upper-ocean.md) — **1**

## Как читать карточки

Карточка каждого источника содержит отдельную самостоятельную русскую часть и отдельную английскую часть. Для реализации приёмника сначала выбирайте `primary` + `operational`, затем проверяйте доступ, протокол, формат, задержку и fallback.
