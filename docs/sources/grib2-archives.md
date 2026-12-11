# Архивы GRIB2 / Historical GRIB2 archives

## Быстрый старт для человека и ИИ / Agent entry point

**Машиночитаемый контракт:** [JSON registry](https://github.com/f2re/weather_source/blob/main/catalog/grib2-access.json), [автономный MD2](https://github.com/f2re/weather_source/blob/main/catalog/grib2-agent.md2), [Python CLI](https://github.com/f2re/weather_source/blob/main/examples/python/grib2_archive.py), [API client](https://github.com/f2re/weather_source/blob/main/examples/python/grib2_api.py). Записи общего каталога: [grib2-archive](categories/grib2-archive.md).

### 1. Выбор

Определить модель/центр, класс (operational_forecast, reforecast, hindcast, reanalysis, observation_derived), сетку, даты UTC, time_basis (init или valid), циклы, lead hours, переменные, уровни, ensemble member, область и бюджет. Для hindcast отдельно указать reference date и hindcast date; для накоплений — интервал. Не подменять модель, разрешение, тип данных или исходную редакцию GRIB. Если пользователь не задал обязательные поля, вывести план/доступные варианты; не начинать массовую загрузку.

### 2. Источники и порядок доступа

| ID | Модель | Метод | Архив |
|---|---|---|---|
| noaa-gfs-s3-archive | GFS | template | Cloud archive; date/product coverage must be probed; GDEX documents copy since 2021. |
| ucar-gfs-025-archive | GFS | catalogue | From 2015-01-15; catalogue advertises migration to AWS, verify actual last cycle. |
| noaa-ncei-gfs-archive | GFS | catalogue | Historical products from 2006; online/tape holdings vary. |
| noaa-gefs-s3-archive | GEFS | template | Probe date, members and GEFS version. |
| noaa-gefs-reforecast | GEFSv12 | catalogue | 2000–2019; reforecast, not historical issued forecast. |
| ecmwf-aws-forecast-archive | IFS | template | AWS retains longer than live portal; probe exact cycles and completeness. |
| ecmwf-mars-archive | IFS | catalogue | Long-term MARS archive; access and edition depend on product. |
| ecmwf-tigge-archive | TIGGE | cdsapi | From October 2006; centres and periods differ. |
| ecmwf-s2s-archive | S2S | cdsapi | From 2015; centre-dependent schedules, publication delay. |
| ecmwf-s2s-reforecasts | S2S | cdsapi | Historical reference/reforecast dates depend on centre and version. |
| dwd-icon-eu-grib-archive | ICON-EU | template | Project published in 2025; determine first date by listing. |
| noaa-hrrr-archive | HRRR | template | Historical collection from 2014-07-30; Alaska/product coverage differs. |
| jma-gpv-dias-archive | JMA GPV | catalogue | Collection from July 2002; per-product GRIB2 dates differ. |
| eccc-cansips-hindcast | CanSIPS | catalogue | Hindcast years around 1990–2020 for documented version; issue availability varies. |
| noaa-mrms-grib2-archive | MRMS | catalogue | AWS collection since 2020; exact date/product probe. |
| iem-mrms-grib2-archive | MRMS | catalogue | Selected products since October 2014; not all old products GRIB2. |
| dwd-open-data | ICON/ICON-EU/ICON-D2 | catalogue | Rolling operational window only. |
| copernicus-cds | ERA5 | cdsapi | ERA5 overall from 1940; individual products differ. |
| wmo-wis2 | any | wis2 | Discovery only; Global Cache minimum 24 hours, not a long-term archive. |

### 3. Исполняемые примеры (Python 3.10+, стандартная библиотека)

```bash
python examples/python/grib2_archive.py list
python examples/python/grib2_archive.py plan --source noaa-gfs-s3-archive --start 2024-06-01 --end 2024-06-02 --cycles 0,12 --leads 0,24
python examples/python/grib2_archive.py fetch --source noaa-gfs-s3-archive --start 2024-06-01 --end 2024-06-01 --cycles 0 --leads 24 --option resolution=0p25 --out weather_data --max-gib 2
python examples/python/grib2_archive.py plan --source noaa-gfs-s3-archive --start 2024-06-01 --end 2024-06-02 --basis valid --cycles 0,12 --leads 24
python examples/python/grib2_archive.py fetch --source dwd-icon-eu-grib-archive --start 2026-02-11 --end 2026-02-11 --cycles 0 --leads 1 --option variable=T_2M --out weather_data
python examples/python/grib2_archive.py discover --query GRIB2 --pages 3
```

Даты включительны, UTC. plan не обращается к сети; URL являются кандидатами. fetch пробует альтернативные шаблоны того же источника, сохраняет raw-файл и JSONL manifest. При частичном успехе возвращает ненулевой код. У шаблонов только явно поддерживаемые продукт/уровень; для иных параметров используйте listing. Бюджет ограничивает суммарные полученные байты; распаковка отдельно ограничена. Файл проверяется по всем GRIB2 framing headers/length/7777, а не только расширению; это не научный контроль данных.

Для catalogue-источников сначала открыть карточку/листинг, выбрать фактические ссылки по датам, скачать:
```bash
python examples/python/grib2_archive.py download-url --url 'https://PROVIDER/ACTUAL_OBJECT.grib2' --out weather_data --max-gib 2
```
Заменить placeholder фактической ссылкой. Для S3 prefix применять aws s3 ls --no-sign-request s3://BUCKET/PREFIX или ListObjectsV2; соблюдать пагинацию. Не угадывать имя из общего каталога. Для NCAR daily_catalogue использовать Web Download, не GLADE paths.

### 4. API ECMWF ECDS/CDS

Установить cdsapi (pip install cdsapi), принять условия выбранного набора, настроить учётные данные по официальной инструкции [ECDS](https://ecds.ecmwf.int/how-to-api) или [CDS](https://cds.climate.copernicus.eu/how-to-api). В форме набора выбрать даты, origin, параметры, уровень, срок, ensemble и формат, скопировать точный словарь Show API request code в request.json. Не переносить названия параметров между наборами. Запуск:

```bash
python examples/python/grib2_api.py --source ecmwf-tigge-archive --request request.json --out result.grib2 --max-gib 2
```

API выполняет реальный заказ; ограничьте запрос по дням/полям до вызова. max-gib проверяется после provider download и не ограничивает сетевой трафик CDS API. Не запрашивайте крупные задания без согласования. MARS и DIAS требуют собственного доступа; скрипт не обходит авторизацию. ZIP/GRIB1 не принимаются как GRIB2.

### 5. WIS2 исторический поиск

```bash
python examples/python/grib2_archive.py discover --query archive --pages 5
python examples/python/grib2_archive.py discover --query hindcast --pages 5
```

Из WCMP2 брать extent, links, rights, collection/id, topic; пройти rel=next. Искать GRIB2, archive, название модели, hindcast, reforecast. GDC не хранит бинарные данные: перейти по архивной ссылке поставщика, выбрать дату/продукт, скачать файл. Global Cache хранит оперативные core данные минимум 24 часа, MQTT не является историческим API. Для новых сообщений использовать [WIS2 guide](wmo-wis2.md) и официальный [wis2downloader](https://github.com/World-Meteorological-Organization/wis2downloader). Не скачивать весь wildcard поток без фильтрации. CanSIPS — пример hindcast, а не старый оперативный прогноз.

### 6. Проверка и выборка полей

```bash
grib_ls -p edition,centre,dataDate,dataTime,validityDate,validityTime,stepRange,shortName,typeOfLevel,level,number result.grib2
grib_copy -w edition=2,shortName=t,typeOfLevel=isobaricInhPa,level=850 result.grib2 t850.grib2
```
Для .bz2/.gz сначала распаковать копию с лимитом места. Для регулярной сетки и bbox допускается wgrib2 -small_grib (запад:восток юг:север); координатная система, crossing antimeridian и сетка проверяются отдельно. Для NOAA .idx можно использовать диапазоны байтов от offset до next_offset-1 с HTTP 206, но проверять все сообщения и не считать совпадение по строке доказательством нужного поля. Скрипт fetch скачивает целые объекты, не обещает серверный subset. Сохраняйте raw, SHA256, init/valid, lead, источник и отсутствующие сроки; проверяйте фактические параметры и уровни, в том числе accumulation/ensemble. Не подменяйте GRIB2 картинкой или NetCDF.

**English:** choose data kind and grid before date/cycle/lead; plan, then fetch bounded files or resolve actual catalogue URLs. GDC discovers metadata, never provides guaranteed historical replay. Explicit API request JSON is required for account datasets. Inspect decoded meteorological keys after structural validation. Documentation reviewed 2026-12-11; live availability is not guaranteed.

### 7. Листинг и точная выборка полей

```bash
# Получить реальные ключи и размеры, а не угадывать имена.
python examples/python/grib2_archive.py objects --source noaa-gfs-s3-archive --prefix gfs.20240601/00/atmos/ --pages 2
python examples/python/grib2_archive.py objects --source noaa-gefs-reforecast --prefix GEFSv12/reforecast/2019/2019010100/ --pages 2
python examples/python/grib2_archive.py objects --source ecmwf-aws-forecast-archive --prefix 20240601/00z/ --pages 2
python examples/python/grib2_archive.py links --url 'https://opendata.dwd.de/weather/nwp/icon-eu/grib/00/t_2m/' --contains grib2.bz2
# Оригинальные сообщения без перекодирования (pip install eccodes).
python examples/python/grib2_select.py input.grib2 --match shortName=t,u,v --match typeOfLevel=isobaricInhPa --match level=500,850 --out selected.grib2
python examples/python/grib2_select.py input.grib2 --match validityDate=20240602 --match validityTime=0,1200 --out valid.grib2
```

S3 objects принимает префикс, выводит JSONL (ключ, размер, URL, время изменения); пагинация ограничена. HTML links фильтрует реальные href, отмечает переход на другой host; это не рекурсивный crawler и не авторизация. Проверять ссылки и условия доступа. grib2_select.py принимает .bz2/.gz и несколько файлов; AND между GRIB-ключами, OR между значениями. Использовать точные значения ecCodes (shortName, paramId, typeOfLevel, level, dataDate, dataTime, validityDate, validityTime, stepRange, number). Не выполняется интерполяция или географическая обрезка. Для area используйте отдельный проверенный инструмент с учётом сетки и долготы.
