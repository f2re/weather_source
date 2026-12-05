# Приём российских прогнозов WIS 2.0: установка и запуск

Эта инструкция позволяет скачать программу, получить первое поле ПЛАВ и
оставить приёмник работать на своём компьютере. Команды относятся к ветке
`feat/russian-model-sources` репозитория `f2re/weather_source`.

**Результат:** исходные файлы GRIB, JSON с их происхождением и параметрами,
база SQLite для исключения повторных загрузок. Для этих публичных потоков
ПЛАВ не нужны личный аккаунт и API-токен. Учётные данные публичных брокеров
уже находятся в конфигурации.

| Выбор | Что принимается |
|---|---|
| `--models plav` | Детерминированный прогноз ПЛАВ / SL-AV |
| `--models enslav` | Ансамблевый ПЛАВ / EnSL-AV |
| `--models plav,enslav` | Обе отечественные модели; это также выбор по умолчанию |
| `--models all` | ПЛАВ, ансамблевый ПЛАВ и российский расчёт ICON-Ru |

ICON-Ru — российская конфигурация международной модели. Если нужны именно
отечественные разработки, используйте `plav,enslav`.

## 1. На каком компьютере запускать

Основной сценарий — **Ubuntu 24.04 LTS**, обычный пользователь с правом `sudo`.
Нужны Python **3.10 или новее**, доступ в Интернет и место для получаемых полей.
Проверка программы выполнена на Linux с Python 3.12. Команды `apt` ниже также
подходят для современных Debian/Ubuntu при выполнении требования к Python.

Входящие порты на компьютере открывать не требуется. Исходящий доступ нужен к:

| Адрес | Для чего |
|---|---|
| `globalbroker.meteo.fr:443`, `globalbroker.inmet.gov.br:443` | Уведомления через WSS; путь `/mqtt` уже настроен |
| `wis2-grep.weather.gc.ca:443` | Поиск последних публикаций командой `recent` |
| `wis2box.mecom.ru:80` | Загрузка самих российских GRIB по ссылкам поставщика |

Для первоначальной установки также нужен доступ к GitHub и серверам пакетов
операционной системы/Python. Адреса брокеров и список разрешённых источников
находятся в [конфигурации](examples/config/wis2_russian_models.json).

### Если у вас Windows

Используйте **WSL с Ubuntu**. Откройте **PowerShell от имени администратора**:

```powershell
wsl --install -d Ubuntu
```

Перезагрузите компьютер, если это предложено установщиком. Откройте Ubuntu
из меню «Пуск» и создайте Linux-пользователя при первом запуске. **Все команды
из следующих разделов вводите в терминале Ubuntu, а не в PowerShell.**

Этот способ установки WSL предусмотрен для Windows 11 и Windows 10 версии
2004/build 19041 или новее. Нативный запуск приёмника непосредственно в Windows
здесь не проверялся; документация ecCodes также обозначает поддержку Windows
как непроверенную. См. [установку WSL](https://learn.microsoft.com/en-us/windows/wsl/install)
и [документацию ecCodes](https://github.com/ecmwf/eccodes-python).

## 2. Скачать и установить

Выполняйте строки по порядку. Если команда завершилась ошибкой, сначала
устраните её причину по разделу «Если не работает».

```bash
sudo apt update
sudo apt install -y git python3 python3-venv python3-pip ca-certificates

cd "$HOME"
git clone --branch feat/russian-model-sources --single-branch https://github.com/f2re/weather_source.git
cd weather_source

python3 --version
python3 -m venv .venv
.venv/bin/python -m pip install --upgrade pip
.venv/bin/python -m pip install -r requirements-wis2.txt

.venv/bin/python -m eccodes selfcheck
.venv/bin/python examples/python/wis2_russian_models.py validate-config
```

Проверьте, что `python3 --version` показывает 3.10 или новее. Для старой системы
с более ранним Python понадобится поддерживаемое окружение; команды ниже не
заменяют системный интерпретатор.

После `selfcheck` должен появиться текст о найденной библиотеке ecCodes и
готовности системы. `validate-config` выводит JSON с `"event": "configuration"`.
Современный пакет ecCodes из PyPI по умолчанию включает необходимую бинарную
библиотеку; устанавливать её отдельно обычно не требуется.

Активация виртуального окружения не нужна: во всех командах явно используется
`.venv/bin/python`. Это помогает избежать ошибки «пакет установлен, но не найден».

Если папка `~/weather_source` уже существует, не клонируйте поверх неё.
Для существующей копии этой ветки используйте раздел «Обновление программы».

## 3. Принять первое поле прямо сейчас

Эта команда ищет до 10 последних уведомлений ПЛАВ и скачивает **не более одного**
проверенного прогностического поля. Рабочее окно ограничено 90 секундами.

```bash
cd "$HOME/weather_source"
.venv/bin/python examples/python/wis2_russian_models.py recent --models plav --limit 10 --max-downloads 1 --duration 90 --output data/russian-nwp
```

Признак успешного приёма — строка с **`"event": "downloaded"`** и путь к файлу.
В заключительной строке `"event": "summary"` счётчик **`downloaded` должен быть
больше нуля**. Код выхода 0 сам по себе не доказывает получение нового файла.

Посмотреть каталог первого поля:

```bash
ls -lh data/russian-nwp/plav
```

`--max-downloads 1` ограничивает число успешных загрузок, но не гарантирует
наличие подходящего поля у поставщика. Если новых файлов нет, смотрите причины
в журнале: возможны уже полученные публикации или поля нулевого срока.
При необходимости повторите поиск с `--limit 100`, сохранив остальные ограничения.

Для последних публикаций обеих отечественных моделей:

```bash
.venv/bin/python examples/python/wis2_russian_models.py recent --models plav,enslav --limit 10 --output data/russian-nwp
```

`recent` получает ограниченную выборку последних уведомлений. Это не команда
скачивания всех сроков расчёта и не восстановление полного архива.

## 4. Включить постоянный приём новых полей

После проверки первого поля запустите:

```bash
cd "$HOME/weather_source"
.venv/bin/python examples/python/wis2_russian_models.py listen --models plav,enslav --broker france-wss --broker brazil-wss --output data/russian-nwp
```

Программа подключается к французскому и бразильскому брокерам через порт 443,
принимает уведомления выбранных российских моделей и скачивает соответствующие
поля. Публичные учётные данные уже настроены.

В начале ожидаются события `connected` и `subscribed`. Поля появляются по мере
публикации расчётов; отсутствие файла сразу после подписки ещё не означает
неисправность. Для немедленной проверки загрузки используется `recent` из
предыдущего раздела.

Оставьте терминал открытым. Для остановки нажмите **Ctrl+C**. После нового
запуска используйте ту же папку `--output`: база сохранит сведения о полученных
публикациях. Одновременно запускайте **один процесс на одну папку данных**.

Если явно нужны также поля ICON-Ru, замените `--models plav,enslav` на
`--models all` в этой же команде.

### Только проверить соединение, без скачивания

```bash
.venv/bin/python examples/python/wis2_russian_models.py listen --models plav,enslav --broker france-wss --broker brazil-wss --inspect --duration 45
```

Здесь `--inspect` запрещает скачивание полей. Успешная подписка за 45 секунд
проверяет транспорт; новые модельные уведомления могут не попасть в это окно.
Для обычного приёма используйте команду выше без `--inspect` и без `--duration`.

## 5. Где находятся данные и как посмотреть срок прогноза

При `--output data/russian-nwp` результат хранится внутри `~/weather_source`:

| Путь | Содержимое |
|---|---|
| `data/russian-nwp/plav/*.grib` | Поля детерминированного ПЛАВ |
| `data/russian-nwp/enslav/*.grib` | Поля ансамблевого ПЛАВ |
| `data/russian-nwp/icon-ru/*.grib` | ICON-Ru, если он включён |
| JSON рядом с каждым GRIB | Исходное уведомление, источник, хеши, результаты декодирования |
| `data/russian-nwp/state.sqlite3` | Учёт полученных публикаций и повторов |

Имя файла — идентификатор публикации. Параметр, уровень, время расчёта и
прогностический интервал можно посмотреть в соответствующем JSON. Этот пример
показывает заголовки последнего сохранённого поля:

```bash
.venv/bin/python - <<'PY'
import json
from pathlib import Path

files = list(Path("data/russian-nwp").glob("*/*.grib"))
if not files:
    raise SystemExit("Полей пока нет: проверьте сообщения downloaded и download_failed.")
latest = max(files, key=lambda p: p.stat().st_mtime)
metadata = json.loads(latest.with_suffix(".json").read_text(encoding="utf-8"))
print("Файл:", latest.resolve())
print("Размер, байт:", latest.stat().st_size)
print("Модель:", metadata["model"])
print(json.dumps(metadata["grib"], ensure_ascii=False, indent=2))
PY
```

В WSL открыть папку данных в Проводнике Windows можно из терминала Ubuntu:

```bash
explorer.exe "$(wslpath -w "$HOME/weather_source/data/russian-nwp")"
```

Программа сохраняет численные поля. Построение карт в неё не входит.

## 6. Постоянная работа как служба Linux

Этот раздел предназначен для **обычного Linux с systemd**. Сначала успешно
выполните `recent` и ручной `listen`, затем остановите ручной приём через Ctrl+C.
Шаблон рассчитан на установку в `~/weather_source` и прямой доступ без прокси.

Готовый файл: [weather-source-wis2.service](examples/systemd/weather-source-wis2.service).
Он запускает ПЛАВ и ансамблевый ПЛАВ через France WSS и Brazil WSS от имени
текущего пользователя и перезапускает процесс после аварийного завершения.

```bash
cd "$HOME/weather_source"
mkdir -p "$HOME/.config/systemd/user"
cp examples/systemd/weather-source-wis2.service "$HOME/.config/systemd/user/"
systemctl --user daemon-reload
systemctl --user enable --now weather-source-wis2.service
systemctl --user status weather-source-wis2.service --no-pager
```

Состояние процесса должно быть `active (running)`. Получение данных проверяйте
по журналу и новым файлам: один статус `active` не доказывает загрузку GRIB.

Чтобы пользовательская служба запускалась при загрузке Linux и продолжала
работу после выхода пользователя:

```bash
sudo loginctl enable-linger "$USER"
```

Просмотр журнала:

```bash
journalctl --user -u weather-source-wis2.service -f
```

Ctrl+C закрывает просмотр журнала, сама служба продолжает работу.

| Действие | Команда |
|---|---|
| Остановить приём | `systemctl --user stop weather-source-wis2.service` |
| Запустить снова | `systemctl --user start weather-source-wis2.service` |
| Перезапустить | `systemctl --user restart weather-source-wis2.service` |
| Отключить автозапуск и остановить | `systemctl --user disable --now weather-source-wis2.service` |

Если проект расположен в другой папке, исправьте `WorkingDirectory` и пути в
`ExecStart` установленного unit-файла, затем выполните `daemon-reload` и `restart`.

В WSL systemd может быть доступен, но служба **не удерживает сам WSL работающим**
и не обеспечивает приём после выключения Windows. Для пробного приёма на Windows
держите Ubuntu и `listen` запущенными. Для работы 24/7 подходит постоянно
включённый Linux-компьютер; сон или выключение останавливают приём.
См. [ограничение WSL](https://learn.microsoft.com/en-us/windows/wsl/systemd).

## 7. Если сеть работает через HTTP-прокси

Для ручного запуска задайте адрес своего прокси. Значение ниже — пример,
`proxy.example` нужно заменить адресом вашей организации:

```bash
export HTTPS_PROXY="http://proxy.example:3128"
export HTTP_PROXY="$HTTPS_PROXY"
.venv/bin/python examples/python/wis2_russian_models.py listen --models plav,enslav --broker france-wss --broker brazil-wss --proxy-env --output data/russian-nwp
```

`--proxy-env` использует HTTP CONNECT для MQTT/WSS. Для `recent` и загрузки
GRIB библиотека requests читает стандартные `HTTP_PROXY`/`HTTPS_PROXY` сама.
Без настроенного прокси параметр `--proxy-env` не нужен.

Служба systemd не наследует эти переменные из открытого терминала. Если прокси
нужен и ей, создайте переопределение командой:

```bash
systemctl --user edit weather-source-wis2.service
```

Вставьте следующий раздел, заменив адрес прокси:

```ini
[Service]
Environment="HTTPS_PROXY=http://proxy.example:3128"
Environment="HTTP_PROXY=http://proxy.example:3128"
ExecStart=
ExecStart="%h/weather_source/.venv/bin/python" -u "%h/weather_source/examples/python/wis2_russian_models.py" listen --models plav,enslav --broker france-wss --broker brazil-wss --proxy-env --output "%h/weather_source/data/russian-nwp"
```

Сохраните изменения и выполните `systemctl --user restart weather-source-wis2.service`.
Персональные учётные данные прокси не добавляйте в Git-репозиторий.

## 8. Если не работает

| Что видно | Что проверить |
|---|---|
| `git clone`: папка уже существует | Перейдите в имеющуюся копию проекта; используйте раздел обновления |
| `No module named ...` | Запускайте через `.venv/bin/python`; повторите установку `requirements-wis2.txt` этим же Python |
| Не создаётся `.venv` | Установите `python3-venv`, проверьте версию Python |
| Ошибка ecCodes | Выполните `.venv/bin/python -m eccodes selfcheck`; смотрите [официальную инструкцию](https://github.com/ecmwf/eccodes-python) |
| `connect_failed`, нет `subscribed` | Проверьте DNS, доступ к брокерам на 443 и необходимость HTTP-прокси |
| `subscribed` есть, новых файлов нет | Дождитесь публикации или остановите `listen` и проверьте `recent`; посмотрите, не указан ли `--inspect` |
| `download_failed` | Прочитайте `reason`; проверьте HTTP-доступ к `wis2box.mecom.ru`, свободное место и права на папку |
| `recent_failed` | Проверьте доступ к канадскому Replay API; повторите позже либо включите `listen`, который получает новые уведомления непосредственно от брокеров |
| `duplicate` / растёт `duplicates` | Эта публикация уже получена; повторная загрузка не требуется |
| `product_filtered` | Поле не прошло отбор прогноза, например имеет нулевую заблаговременность; причина есть в журнале |
| `queue_dropped` больше 0 в итоговой сводке | Очередь переполнялась; полнота приёма за этот период не подтверждена |
| `systemctl --user` не подключается к bus | Раздел службы требует запущенного пользовательского systemd; используйте пока ручной `listen` |

Коды выхода: **0** — выполнение без зарегистрированных ошибок;
**1** — ошибки загрузки/получения, отсутствие подтверждённой подписки либо потери
в очереди; **2** — ошибка аргументов, конфигурации или запуска. Счётчик
`downloaded`, наличие файла и его сроки проверяются отдельно.

В данной версии очередь находится в памяти, а автоматическое полное
восстановление пропусков не реализовано. Повторное подключение к брокеру и
перезапуск службы сами по себе не возвращают все пропущенные уведомления.
Для первого развёртывания достаточно описанных шагов; для полного архива
требуются отдельный журнал и восстановление за заданный интервал.

## 9. Обновление программы

Остановите работающий приёмник: Ctrl+C для ручного процесса или командой службы:

```bash
systemctl --user stop weather-source-wis2.service
```

Для копии, созданной по этой инструкции, находящейся на ветке
`feat/russian-model-sources` и без собственных изменений исходников:

```bash
cd "$HOME/weather_source"
git pull --ff-only
.venv/bin/python -m pip install -r requirements-wis2.txt
.venv/bin/python -m eccodes selfcheck
.venv/bin/python examples/python/wis2_russian_models.py validate-config
```

После успешных проверок запустите приёмник тем же способом, что раньше.
Для службы: `systemctl --user start weather-source-wis2.service`.
Папка данных сохраняется. Собственные изменения файлов разберите перед
обновлением; `--ff-only` не переписывает их принудительно.

## 10. Дополнительные сведения

- [Описание российских моделей и источников](docs/sources/russian-models.md).
- [Протокол получения реальных полей 5 декабря 2026 года](docs/verification/russian-wis2-2026-12-05.md).
- [Исходный код приёмника](examples/python/wis2_russian_models.py).
- [Конфигурация наборов и брокеров](examples/config/wis2_russian_models.json).
- [Установка и selfcheck ecCodes](https://github.com/ecmwf/eccodes-python).
- [Установка WSL](https://learn.microsoft.com/en-us/windows/wsl/install).
- [Параметры службы systemd](https://www.freedesktop.org/software/systemd/man/latest/systemd.service.html).
- [Пользовательские службы после выхода: enable-linger](https://www.freedesktop.org/software/systemd/man/latest/loginctl.html).

Проверка при подготовке этой инструкции, **5 декабря 2026 года**:

- Зависимости установлены в новое виртуальное окружение Linux/Python 3.12.
- `eccodes selfcheck`, `validate-config` и офлайн `replay --inspect` успешны.
- Проверены синтаксис 15 блоков Bash, внутренние ссылки и соответствие команд CLI.
- Повторный живой запрос `recent` дважды завершился `ReadTimeout` со стороны
  пути к Replay API; нового GRIB в этой повторной проверке не получено.
- Инструкция и unit-файл прошли независимую проверку по коду. Запуск службы
  после перезагрузки, нативный Windows и установка на компьютер пользователя
  не выполнялись; среда подготовки не позволила выполнить systemd-проверку.

Результаты ранее выполненной загрузки настоящих полей приведены в отдельном
протоколе выше. Проверка собственного развёртывания — появление `downloaded`
и файла GRIB после команд разделов 3–4.
