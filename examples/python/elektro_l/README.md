# Электро-Л: получение численных измерений МСУ-ГС

Дата исследования: 2026-12-06. HRIT — продукт передачи xRIT с цифровыми отсчётами, не сырая телеметрия L0. Не подменять численные измерения RGB/JPEG/PNG/WMS. Авторитетный реестр: [catalog/sources/elektro-l.yaml](../../../catalog/sources/elektro-l.yaml); задания: [AGENTS.md](AGENTS.md).

## Параметры доступа

| Источник | Endpoint / авторизация | Статус |
|---|---|---|
| Nolle Engineering, Электро-Л3 | https://data.nolle.engineering/data/latest/products.json — HTTPS, без токена | Метаданные 20261206T1212 подтверждены: 28 216 529 байт, 62 файла, complete=true; сам ZIP не скачан в среде подготовки |
| НЦ ОМЗ | FTP ntsomz.gptl.ru:2121, опубликованные общие реквизиты electro/electro; ELEKTRO_FTP_HOST, ELEKTRO_FTP_PORT, ELEKTRO_FTP_USER, ELEKTRO_FTP_PASSWORD | Стороннее сообщение, FTP и каталоги не проверены; только разрешённый доступ, FTP не шифруется |
| ФФД ДЗЗ | https://next.gptl.ru ; https://s3.gptl.ru ; https://api.gptl.ru/stac/api/v1/catalogs/roscosmos-opendata/collections | STAC отвечает; УФД L1.0/L1.5 документированы, открытый endpoint не установлен; L3BT9 — не raw, проверять dtype, palette, scale/offset, единицы |
| WIS2 | https://wis2-gdc.weather.gc.ca/collections/wis2-discovery-metadata/items | Elektro/Electro-L — 0, MSU-GS — нерелевантная запись; отсутствие по запросу не доказывает отсутствие потока |
| EUMETCast | https://www.eumetsat.int/eumetcast | Историческое упоминание; действующий поток не подтверждён |
| Прямой приём | SatDump HRIT/LRIT/RDAS; для Электро-Л3 HRIT 1691 МГц по Nolle | Аппаратное направление, частота и режим зависят от КА |

## Запуск (Python 3.10+, Linux)

```bash
git clone https://github.com/f2re/weather_source.git
cd weather_source/examples/python/elektro_l
python3 -m venv .venv
source .venv/bin/activate
python elektro.py latest
python elektro.py list
python elektro.py fetch --out raw
python elektro.py fetch --slot 20261206T1212 --out raw
python elektro.py verify raw/hrit_20261206T1212.zip
pip install -r requirements.txt
python elektro.py decode raw/hrit_20261206T1212.zip products/20261206T1212.nc
python -m unittest -v
```

На Windows активировать .venv\Scripts\Activate.ps1. Пример исторического ID заменять актуальным после истечения срока хранения. Для загрузчика сторонние зависимости не нужны. Не коммитить raw, NetCDF, реальные ключи.

```bash
python elektro.py ftp
python elektro.py stac
python elektro.py stac --collection roscosmos-opendata.EL_ARCM.MSU-GS.L3BT9.2025.04.10
python elektro.py wis2
```

FTP только проверяет авторизацию и перечисляет корень. Не подбирать пароли и закрытые пути. STAC и WIS2 — поиск метаданных, не подтверждение L1 или существования конкретной темы MQTT.

## HRIT API и технические сведения

- Спецификация API: https://gitlab.nolle.engineering/tools/elektro-hrit-data/-/raw/main/DATA_INTERFACE.md
- Проект: https://nolle.engineering/en/elektro-l3-ground-station/hrit-array/ ; https://gitlab.nolle.engineering/tools/elektro-hrit-data
- GET /data/latest/products-latest.json, /data/latest/status.json, /data/latest/products.json; опрос не чаще 5 мин; слоты каждые три часа в xx:12 UTC, архив 30 суток. Время съёмки брать из заголовка/имени, а не из времени приёма.
- GET /products/<slot>/result.json, /products/<slot>/hrit_<slot>.zip, /products/<slot>/calibration.json, /products/<slot>/projection.json.
- Пример: https://data.nolle.engineering/products/20261206T1212/hrit_20261206T1212.zip ; https://data.nolle.engineering/products/20261206T1212/result.json
- Вендорский скрипт: https://data.nolle.engineering/examples/fetch_hrit.py
- 60 сегментов (10 каналов × 6), PRO/EPI, manifest с SHA-256; 2784×464 в сегменте, 2784×2784 в диске; 10-битные DN, wavelet-сжатие. VIS не исходное километровое разрешение.
- Каналы 1–10: 00_6, 00_7, 00_9, 03_8, 06_4, 08_0, 08_7, 09_7, 10_7, 11_9. Номинальные диапазоны мкм: 0.50–0.65; 0.65–0.80; 0.80–0.90; 3.5–4.0; 5.7–7.0; 7.5–8.5; 8.2–9.2; 9.2–10.2; 10.2–11.2; 11.2–12.5. Сверять с конкретным прибором.
- ИК BT=LUT[DN]×scale, K. VIS: единицы не подтверждены, сохранять DN. Канал 10 пуст (0%); CH1–3 99,6%, CH4–9 100% по метаданным проверенного сеанса. complete не означает полезность каждого канала.
- Satpy https://github.com/pytroll/satpy ; https://github.com/pytroll/satpy/blob/main/satpy/etc/readers/electrol_hrit.yaml ; https://pypi.org/project/pyPublicDecompWT/ ; https://github.com/SatDump/SatDump ; https://github.com/opensatelliteproject/xritparser
- НИЦ Планета, LRIT/HRIT MSI 2012: https://www-cdn.eumetsat.int/files/2020-04/pdf_electro_l_hrit_msi.pdf (для раннего КА, отдельно проверить модификации). ВМО OSCAR: https://space.oscar.wmo.int/instruments/view/msu_gs
- FTP описание: https://blog.metislair.com/docs/Radio/L%20band%20weather%20satellite%20reception%20guide.html ; исторический L15 https://habr.com/ru/articles/186560/
- ФФД ДЗЗ: https://s3.gptl.ru/geoportal-public/user-guide/v0.1/index.html ; https://s3.gptl.ru/geoportal-public/pro-guide/v1/index.html ; запрос доступа fddzz@ntsomz.ru.

## Качество, эксплуатация, ограничения

fetch выбирает последний complete-слот, проверяет размер, manifest, SHA-256, структуру 62 файлов, сохраняет ZIP атомарно. Повторный запуск не скачивает уже проверенный архив. decode получает DN и ИК BT через Satpy, сверяет LUT, пишет NetCDF с GEOS-привязкой и базовыми масками. Пустой CH10 маркируется, BT=NaN, а не 0 K. Базовые маски не выявляют все заполненные строки; научная приёмка обязательна.

Сохранять ZIP, метаданные, время сканирования, КА, хэши, геометрию, версии ПО. Электро-Л3 (~14.5° з.д. по Nolle) не охватывает всю РФ; для России приоритетны официальные данные подходящего КА, в частности Электро-Л5 (~76° в.д. по ВМО, позицию перепроверить). Не подменять другим КА или L3-мозаикой.

Офлайн проверены синтетический ZIP, ошибки checksum и неполноты и ID слота. Сетевой CLI, реальный ZIP, Satpy/NetCDF, FTP не испытаны (нет DNS в среде подготовки). Не сертифицированный оперативный комплекс. Задачи приёмщика в AGENTS.md.

Атрибуция: Data and images: Elektro-L3 HRIT community array, Nolle Engineering (https://nolle.engineering/elektro-l3-ground-station/hrit-array/). Проверять условия перед перераспространением.
