# Российские модели: источники полей и приём через WIS 2.0

Проверено **5 декабря 2026 года**. Получены реальные прогностические поля
ПЛАВ / SL-AV, ансамблевого ПЛАВ и ICON-Ru. Проверены контрольные суммы уведомлений,
сроки расчёта, параметры и сетки GRIB. [Протокол проверки](../verification/russian-wis2-2026-12-05.md)
отделяет загрузку конкретных полей от проверки MQTT-соединения.

## Какие источники использовать

| Задача | Источник | Что установлено |
|---|---|---|
| Текущие среднесрочные детерминированные поля | [ПЛАВ / SL-AV через WIS2](generated/ru-hmc-plav-wis2.md) | Получен сегодняшний GRIB2; сетка образца 0,5° |
| Вероятности, квантили, средние и разброс ансамбля | [EnSL-AV / ПЛАВ20 через WIS2](generated/ru-hmc-enslav-wis2.md) | Получен сегодняшний производный ансамблевый GRIB2; сетка образца 0,5° |
| Региональные поля Северной Евразии | [ICON-Ru через WIS2](generated/ru-hmc-icon-wis2.md) | Получен сегодняшний GRIB2; сетка 0,25° |
| Отдельная продукция международного обмена | [Российские бюллетени через шлюз DWD](generated/ru-hmc-plav-dwd-gts.md) | Получен HHXB85RUMS: H850, +6 ч, GRIB1, 1,5° |
| Исследования внутрисезонного прогноза и рефоркастов | [HMCR/RUMS в S2S / ECDS](generated/ru-hmcr-s2s-ecds.md) | Подтверждены описание и условия; нужен аккаунт и токен |
| Сезонные прогнозы ПЛАВ и ГГО | [Архив СЕАКЦ](generated/ru-neacc-plav-ggo-seasonal.md) | Подтверждено описание бинарных полей; файл в этой проверке не получен |
| Сезонные рефоркасты и десятилетние прогнозы ИВМ РАН | [Архив ИВМ / СЕАКЦ](generated/ru-neacc-inm-hindcasts.md) | Подтверждено описание текстовых полей; файл не получен |
| Старый недельный экспорт GRIB | [Прежние ссылки Гидрометцентра](generated/ru-hmc-legacy-grib.md) | Есть официальный индекс; актуальная модель и свежесть бинарников не установлены |

**ПЛАВ / SL-AV — российская разработка.** ICON-Ru и COSMO-Ru — российские
оперативные конфигурации международных модельных ядер. Поэтому приёмник по
умолчанию выбирает только `plav` и `enslav`; `icon-ru` включается отдельно.
Иностранные расчёты ICON, IFS, GFS и другие продукты в эти профили не входят.

Официальное [описание региональной системы](https://meteoinfo.ru/en/srf-system-about)
называет ICON-Ru основной системой с осени 2025 года, а COSMO-Ru — предыдущей.
Старое упоминание COSMO в презентации или ссылка на карту не подтверждают
действующий открытый поток COSMO-Ru в GRIB. Точный современный набор COSMO-Ru
в этой проверке не установлен.

## Где в этой схеме Франция, Москва и Германия

Название системы — **WIS 2.0**. Брокер передаёт уведомления со ссылками на поля.
Сами GRIB загружаются отдельным HTTP(S)-запросом. Это позволяет подписаться
через Францию, а российское поле получить непосредственно с московского узла.

| Сервис | Роль | Адрес |
|---|---|---|
| Météo-France | Global Broker | `globalbroker.meteo.fr:8883`; WSS `:443/mqtt` |
| INMET, Бразилия | Global Broker | `globalbroker.inmet.gov.br:8883`; WSS `:443/mqtt` |
| CMA, Китай | Global Broker | `gb.wis.cma.cn:8883` |
| NOAA/NWS, США | Global Broker | `wis2broker.globaldata.nws.noaa.gov:8883` |
| DWD, Германия | Global Discovery Catalogue, Global Cache, шлюз GTS → WIS2 | [Каталог](https://wis2.dwd.de/gdc/collections/wis2-discovery-metadata) |
| Росгидромет / Москва | Узел производителя, метаданные, уведомления и поля | [API узла](http://wis2box.mecom.ru/oapi/) |
| ECCC, Канада | Replay API опубликованных уведомлений | [Коллекция WNM](https://wis2-grep.weather.gc.ca/collections/wis2-notification-messages) |

Публичные учётные данные брокеров — `everyone` / `everyone`. Адреса взяты из
[официального перечня ВМО](https://community.wmo.int/site/knowledge-hub/programmes-and-initiatives/wmo-information-system-wis/wis-20-global-services).
В некоторых карточках GDC ещё указан прежний адрес NOAA
`wis2globalbroker.nws.noaa.gov`; конфигурацию следует сверять с действующим
перечнем глобальных служб.

В полученных российских уведомлениях установлено **`cache: false`**. Даже тема
`cache/...` в таком случае содержит ссылку на исходный московский HTTP-сервер.
Два брокера дают резервирование доставки уведомлений, но не доказывают наличие
двух независимых копий каждого GRIB. Проверенный немецкий шлюз предоставляет
дополнительный путь для отдельного бюллетеня; он не является полным зеркалом
нынешних полей ПЛАВ с шагом 0,5°.

## Точные наборы и темы

У действующих наборов разные centre-id. Поиск только `ru-roshydromet` или
подписка только на старую ветвь может пропустить текущие публикации.

| Модель | Точный `metadata_id` |
|---|---|
| ПЛАВ, детерминированный | `urn:wmo:md:ru-roshydromet-wmc:forecast.medium-range.deterministic.global.sl-av` |
| ПЛАВ, ансамблевый | `urn:wmo:md:ru-roshydromet-wmc:forecast.medium-range.probabilistic.global.sl-av` |
| ICON-Ru | `urn:wmo:md:ru-roshydromet-ladnwp:forecast.short-range.deterministic.limited-area.icon` |

Темы уведомлений:

```text
cache/a/wis2/ru-roshydromet-wmc/data/core/weather/prediction/forecast/medium-range/deterministic/global
cache/a/wis2/ru-roshydromet-wmc/data/core/weather/prediction/forecast/medium-range/probabilistic/global
cache/a/wis2/ru-roshydromet-ladnwp/data/core/weather/prediction/forecast/short-range/deterministic/limited-area
```

Для уведомлений исходного узла вместо первого сегмента `cache` используется
`origin`. Приёмник проверяет тему **вместе с** точным `metadata_id`.
Название модели в имени файла, страна брокера и подстрока `RUMS` сами по себе
не дают разрешения на загрузку.

В DWD GDC также остались прежние записи
`urn:wmo:md:ru-roshydromet:wmc-moscow.forecast.medium-range.deterministic.global.sl-av`
и `urn:wmo:md:ru-roshydromet:wipps-dc.forecast.short-range.deterministic.limited-area.icon`.
Они сохранены в явном списке совместимости. Выборки по этим старым ID во время
проверки не вернули сообщений; новые профили используют действующие ID.

Записи можно повторно проверить запросом:

```text
https://wis2.dwd.de/gdc/collections/wis2-discovery-metadata/items?f=json&q=roshydromet&limit=100
```

В срезе проверки возвращены 12 записей, из них пять имеют нужные NWP MQTT-каналы.
Сезонные и внутрисезонные карточки с описанием **карт** и ссылкой `service-desc`
не включены в список приёма GRIB только на основании наличия в GDC.

## Программа

Исходный код:
[`examples/python/wis2_russian_models.py`](https://github.com/f2re/weather_source/blob/main/examples/python/wis2_russian_models.py).
Профили и лимиты:
[`examples/config/wis2_russian_models.json`](https://github.com/f2re/weather_source/blob/main/examples/config/wis2_russian_models.json).

Нужен Python 3.10+ и зависимости из `requirements-wis2.txt`:

```bash
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements-wis2.txt
python examples/python/wis2_russian_models.py --help
python examples/python/wis2_russian_models.py validate-config
python examples/python/wis2_russian_models.py list
```

Команды запускаются из корня репозитория. В окружениях, где пакет ecCodes не
содержит системную библиотеку, установить её по
[официальной инструкции ecCodes Python](https://github.com/ecmwf/eccodes-python).
Без ecCodes можно читать справку и проверять конфигурацию; загрузка с заявлением
проверенного GRIB требует рабочего декодера.

### Получить доступные сейчас прогнозы

```bash
python examples/python/wis2_russian_models.py recent --limit 3 --output data/russian-nwp
```

`recent` делает ограниченные запросы к канадскому Replay API для выбранных
действующих наборов, а затем пропускает уведомления через тот же фильтр и
загрузчик. Это удобная проверка первоначальной установки и получение последних
публикаций. Команда не восстанавливает весь архив, не обходит все страницы и
не гарантирует полноту пропущенного за длительное время расчётного цикла.

Для явно выбранной модели или всех трёх систем:

```bash
python examples/python/wis2_russian_models.py recent --models plav --limit 3 --output data/plav
python examples/python/wis2_russian_models.py recent --models all --limit 10 --output data/russian-all
```

Верхние записи ансамблевого набора могут содержать нулевой срок. Приёмник
отбрасывает их как не имеющие положительной заблаговременности. Если после
маленькой выборки нет скачиваний, проверить причины отказов и увеличить
`--limit` в допустимых пределах; не ослаблять проверку происхождения.

### Постоянный приём новых уведомлений

```bash
python examples/python/wis2_russian_models.py listen --output data/russian-nwp
```

По умолчанию используются профили глобальных брокеров из конфигурации.
Ограниченная проверка через WSS на порту 443:

```bash
python examples/python/wis2_russian_models.py listen --broker france-wss --broker brazil-wss --duration 45 --inspect
```

Если в окружении используется HTTP-прокси, передать `--proxy-env`:

```bash
python examples/python/wis2_russian_models.py listen --broker france-wss --broker brazil-wss --proxy-env --duration 45 --inspect
```

Пароли прокси берутся из окружения и не должны записываться в конфигурацию
репозитория. `--inspect` проверяет уведомления, но не скачивает GRIB.
Успешное соединение и подтверждённая подписка при нуле сообщений означают
только исправность транспортного пути в это окно наблюдения. Прогнозные
публикации приходят пакетами после расчёта модели, а не непрерывно каждую секунду.

### Повторяемая проверка по сохранённым уведомлениям

```bash
python examples/python/wis2_russian_models.py replay --input tests/fixtures/wis2_russian_models.jsonl --models all --inspect
```

Файл содержит реальные WNM с датированными ссылками. Уведомления подходят для
проверки фильтра без сети, но поля по старым URL могут быть удалены после срока
хранения. Для новой загрузки использовать `recent`. Повторная обработка одной
публикации с общей базой состояния не должна повторно скачивать тот же продукт.

### Что проверяет приёмник

1. Структуру WNM и допустимый размер уведомления; поддерживаются прежний
   `version: v04` и современный `conformsTo` WNM 1.3.
2. Точное соответствие выбранному набору и его MQTT-теме. Наблюдения, другие
   модели и неизвестные metadata ID не допускаются.
3. Ссылку на GRIB, разрешённые узлы, ограничение размера, длину и контрольную
   сумму, если они указаны. В реальных российских сообщениях digest SHA-512
   записан в **base64**, а не в hex.
4. Заголовки каждого GRIB-сообщения: российский центр, прогнозный процесс,
   положительный конец прогнозного интервала. Неизвестные данные не считаются
   прогнозом по расширению файла.
5. Успешное завершение записи до фиксации загрузки в SQLite. Файл сохраняется
   атомарно вместе с JSON происхождения; исходный GRIB не заменяется картинкой.

Дубликаты между брокерами распознаются по идентичности данных и публикации,
а не по UUID уведомления или имени сервера. Исправленная публикация должна
обрабатываться отдельно. MQTT callback только ставит уведомления в ограниченную
очередь; загрузка не задерживает сетевой цикл подписчика.

Это компактный приёмник для одного экземпляра процесса с одной базой состояния.
Для круглосуточной эксплуатации нужны контроль диска, перезапуск процесса,
мониторинг сроков расчёта и полноценное восстановление пропусков. Один `recent`
с ограниченным числом записей не является гарантией полного архива.

Очередь находится в памяти. При переполнении счётчик `queue_dropped` увеличивается,
но автоматически подтверждённое paho сообщение QoS1 может быть потеряно для
этого процесса. Увеличение очереди помогает пережить короткий пакет уведомлений;
гарантированное восстановление всех пропусков требует отдельного устойчивого
журнала или полного обхода нужного интервала Replay API. При завершении процесса
ненулевой счётчик потерь приводит к ненулевому коду выхода.

## Что показала проверка реальных заголовков

| Признак | ПЛАВ | Ансамблевый ПЛАВ | ICON-Ru |
|---|---|---|---|
| `centre` | `4 / rums` | `4 / rums` | `4 / rums` |
| `generatingProcessIdentifier` образца | 144 | 144 | 255 |
| `typeOfGeneratingProcess` | 4 | 4 | 2 |
| Конец прогнозного интервала | +63 ч | +3 ч | +63 ч |
| Фактическая сетка образца | 0,5° | 0,5° | 0,25° |

Число **4**, а не 34, соответствует центру Moscow в этих файлах. При этом
номер процесса сам по себе не является универсальным названием модели:
он интерпретируется совместно с центром, точным набором и описанием поставщика.

У образца ICON-Ru есть телекоммуникационная оболочка перед GRIB. Кроме того,
`typeOfProcessedData=an` и `forecastTime=0`, хотя это накопленные конвективные
осадки от 0 до +63 часов с `typeOfGeneratingProcess=2`. Проверка только первых
четырёх байт или только начального срока ошибочно исключила бы такое поле.
Отбор учитывает конец интервала и смысл прогностического процесса.

У ПЛАВ детерминированный набор в действительности содержит
`typeOfGeneratingProcess=4`. Поэтому значение этого ключа не заменяет
официальный metadata ID при разделении детерминированного и ансамблевого потока.

## Сетка модели и сетка выдачи

Полное разрешение расчёта не означает, что такая же сетка доступна в открытом
международном обмене. В проверенных GRIB ПЛАВ обнаружена сетка 0,5°; старый
бюллетень ПЛАВ через DWD имеет шаг 1,5°. Расчётная конфигурация ПЛАВ10 описывается
на существенно более мелкой переменной сетке.

Для ICON-Ru официально различаются полная система с вложением около 6,5 км
и открытый WIS2-поднабор 0,25° на 72 часа. Современная карточка ансамблевого
WIS2-набора описывает ПЛАВ20; старые характеристики EnSL-AV на сайте модели
не следует переносить на неё без проверки.

Поэтому параметры сетки, уровень, время начала, заблаговременность, вид
накопления и единицы следует читать из каждого файла и сохранять в своей
базе рядом с исходным продуктом.

## Архивный маршрут: HMCR / S2S / ECDS

[S2S forecasts](https://ecds.ecmwf.int/datasets/s2s-forecasts) и
[S2S reforecasts](https://ecds.ecmwf.int/datasets/s2s-reforecasts) содержат
российский вклад **HMCR / RUMS**. В запросе нужен этот центр; без фильтра
S2S возвращает продукцию многих стран.

Актуальная [таблица S2S](https://confluence.ecmwf.int/spaces/S2S/pages/40796876/Models)
указывает для HMCR прогноз до 46 суток, 40 возмущённых членов и контроль,
еженедельный запуск по четвергам и задержку открытого доступа 48 часов.
Атмосферные поля архивируются в GRIB2 на общей сетке 1,5°. Период рефоркастов
текущей конфигурации — 1991–2020; исторические версии отличаются.

Рабочий порядок получения: войти в ECDS, принять условия набора, выбрать HMCR,
даты, параметры и уровни, затем скопировать сгенерированный CDS API-запрос.
В запросах MARS-формата используется `origin: rums`. Формы ECDS и MARS могут
генерировать разный синтаксис; не смешивать их поля вручную.

С **27 мая 2026 года** прежний ECMWF Web API для S2S/TIGGE закрыт. Использовать
ECDS и `cdsapi` согласно
[руководству миграции](https://confluence.ecmwf.int/spaces/DAC/pages/462894687/User+guide+for+migration+of+S2S+and+TIGGE+to+ECDS).
Скачивание с пользовательским токеном здесь не выполнялось. Этот маршрут
относится к внутрисезонной системе, а не к полному архиву нынешней ПЛАВ10/20.
В актуальном списке TIGGE HMCR не подтверждён; TIGGE не добавлен как источник
российских моделей.

## Что ещё требует подтверждения

СЕАКЦ описывает бинарные сезонные поля ПЛАВ/ГГО 144×73 и текстовые поля ИВМ РАН.
В этой проверке их прямое получение не удалось подтвердить. Поэтому в каталоге
они имеют `access.level: unverified` и не используются автоматическим приёмником.
Бинарная запись без описания контейнера, типа чисел, порядка байт и пропусков
не должна называться GRIB или декодироваться по предположению.

Старые недельные `.bin` на `mcc.meteorf.ru` оставлены как исторический маршрут
с непроверенной актуальностью. ЕСИМО и ВНИИГМИ-МЦД могут быть ведомственными
источниками, но конкретный открытый endpoint модельных полей в этой работе
не установлен. Для получения полной расчётной сетки, нестандартных параметров
или продолжительного ведомственного архива следует обращаться к владельцу
продукции с конкретным перечнем полей, сроков и прав использования.

## English summary

Live verification recovered real Russian SL-AV deterministic and ensemble
GRIB2 fields and Russian-operated ICON-Ru fields. Exact WCMP2 metadata IDs and
topics are required; country names and filename substrings are insufficient.
The default receiver selects the domestic `plav` and `enslav` profiles, while
the international-model configuration `icon-ru` is an explicit choice.

France and Brazil WSS connections and subscriptions were tested independently
of downloading actual forecast notifications from the Canadian Replay API.
All tested native Russian products used `cache=false` and pointed to Moscow
HTTP downloads. The exact HHXB85RUMS GTS bulletin also worked through DWD HTTPS.
This is not a complete mirror of the native half-degree SL-AV products.

Use `recent` for a bounded initial retrieval, `listen` for live MQTT intake and
`replay` for saved WNM testing. Integrity, all GRIB messages, positive forecast
end steps and persistent duplicate detection are checked. See the dated
verification report for precise evidence and limits. HMCR S2S historical data
is a separate ECDS route requiring an account and current dataset terms.
