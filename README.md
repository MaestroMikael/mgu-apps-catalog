# Приложения для BMW MGU

**161 приложение** · 36 с готовым пакетом · 39 источников · обновляется каждый день

Что запускается на головных устройствах BMW MGU (iDrive 7 / iDrive 8): что делает, чем уникально, где грабли, как выглядит и откуда ставится.

**Сайт с поиском, фильтрами и страницами приложений:** https://maestromikael.github.io/mgu-apps-catalog/

## Поставить в машину

1. Store → **Settings → Sources → Add source**
2. Вставьте каталог:

   ```
   https://raw.githubusercontent.com/MaestroMikael/mgu-apps-catalog/main/catalog.json
   ```

3. Либо добавьте репозиторий `MaestroMikael/mgu-apps-catalog` целиком и выберите релиз `catalog`.

В каталоге видны только приложения с готовым пакетом. Остальные ставятся из источника автора — он указан в карточке каждого приложения.

## Что внутри

| Раздел | Приложений | Например |
|---|---|---|
| [Приборка и HUD](#приборка-и-hud) | 26 | Aref HUD, Cluster Centre, Cluster Info |
| [Диагностика и сервис](#диагностика-и-сервис) | 15 | Battery & Electrical, Car Care, DPF Monitor |
| [Замеры и телеметрия](#замеры-и-телеметрия) | 8 | Brake Test, Drag Timer, Drive Log |
| [Данные с машины](#данные-с-машины) | 11 | Benspa Vitals, Eco Coach, eDrive |
| [Музыка, видео, игры](#музыка-видео-игры) | 22 | Car Lyrics, Doodle Jump, Doom |
| [Комфорт и салон](#комфорт-и-салон) | 9 | Ambient (aref), Ambient config, G21 Ambient |
| [Система и сеть](#система-и-сеть) | 20 | Active Sound, AirPlay, AirPlay receiver |
| [Прочее](#прочее) | 9 | Aref Apps, Aref Carwatch, Bimmer Code |

Плюс 41 копия и служебный компонент — свёрнуты в конце страницы.

## Рекомендую начать с

![Cluster Themes](screens/cluster_themes/01.png)

### Cluster Themes

Полностью перерисовывает приборку: 13 тем — GT3, M, M view, Sport, Vector, Minimal, Track, Drag (0–100), Rally (G-метр), Retro 80s, Cruise, Dyno, Ribbon. Тема может следовать за кнопками SPORT / COMFORT / ECO PRO.

> Умеет вставлять карту Waze внутрь темы (hosting, cluster-render ≥0.8.2) и работать одновременно с HUD-раскладкой (≥0.5.1).

ID7 · проверено на машине · MIT · нужен: `cluster-render>=0.5.1` · [репозиторий](https://github.com/bimmer-lab/apps)

![HUD Widgets](screens/idrive_hud_widgets/01.png)

### HUD Widgets

Свои показания на лобовом стекле: передача, лампы переключения, наддув, температуры масла, ОЖ и впуска, G-метр и поездка — десять раскладок в Classic, M и Night.

> Работает вместе с темой приборки (cluster-render ≥ 0.5.1), а не вместо неё.

ID7 · проверено на машине · MIT · [репозиторий](https://github.com/bimmer-lab/apps)

![M-Copilot](screens/m_copilot/01.png)

### M-Copilot

ИИ-штурман: отвечает на вопросы данными самой машины — живые значения, сообщения, сервисный лист, память ошибок с расшифровками BMW, быстрый опрос ЭБУ.

> Не «чат про машину», а чат с машиной: ответ строится на её текущих данных.

ID7 · не проверено · GPL-3.0 · [репозиторий](https://github.com/hexlay/idrive7-custom-apps)

### DPF Monitor

Сажевый фильтр дизеля: загрузка сажи, регенерации, интервалы и история, плюс живые данные по регенерации.

> Единственный DPF-монитор под MGU: видно, когда фильтр начал прожиг и сколько ему осталось.

ID7 · не проверено · GPL-3.0 · [репозиторий](https://github.com/NamelsMissing/mgu-apps)

![Cluster Metrics](screens/cluster_metrics/01.jpg)

### Cluster Metrics

«Stock+» для приборки и HUD: штатные шкалы, карта и HUD остаются, но добавляются расход и живая мощность под скоростью, передача рядом с D, реальное торможение колодками (отдельно от рекуперации), температуры по углам.

> Не заменяет приборку целиком, а вписывает данные в свободные места — можно держать штатный вид. Виджеты справа переключаются кнопкой BC на руле.

ID7 · проверено на машине · GPL-3.0 · нужен: `cluster-render>=0.4.0` · [репозиторий](https://github.com/chyiz/mgu-apps)

![Spotify](screens/spotify/01.png)

### Spotify

Spotify Connect на центральном экране: паринг QR-кодом с телефона, очередь, лайки, переключение между устройствами Spotify.

> Единственный способ управлять Spotify с головы без CarPlay — работает поверх любого источника звука.

ID7 · не проверено · GPL-3.0-or-later · нужен: `renderer` · [репозиторий](https://github.com/hexlay/idrive7-custom-apps)

![Maps on cluster](screens/robertn_waze_cluster/01.jpg)

### Maps on cluster

Показывает карту CarPlay или Android Auto на приборной панели, по желанию — и на HUD. На поддерживаемых машинах включается сам после установки и перезагрузки головы.

> Единственный способ видеть карту в приборке без телефона на кронштейне: работает и с CarPlay, и с Android Auto.

ID7 · проверено на машине · GPL-3.0 · нужен: `cluster-render`, `waze-on-cluster` · [репозиторий](https://github.com/robertnisipeanu/idrive-apps)

![Parked Games](screens/parked_games/01.png)

### Parked Games

Восемь игр в одном приложении: Lane Runner, Paddle Duel, Canyon Glide, Rev Keeper, Brick Breaker, Block Drop, Sketchpad и шахматы.

> Единственный набор, где управление только штурвалом iDrive и жёсткая блокировка «только на стоянке» (≤15 км/ч) — играет не сломать.

ID7 · не проверено · MIT · [репозиторий](https://github.com/MaxxxFoka/IDRIVE7GAMES)

## Все приложения

<details>
<summary><b>Приборка и HUD</b> — 26</summary>

| Приложение | Что делает | HMI | Статус | Лицензия |
|---|---|---|---|---|
| [Aref HUD](https://github.com/arefahmad/idrive7-apps) | Свои показания на лобовом стекле из набора arefahmad. | ID7 | не проверено | MIT |
| [Cluster Centre](https://github.com/eroobeeroo/idrive7-cluster-info) | Штатная приборка остаётся, но её центр занимают страницы живых данных: температуры, топливо и наддув, прогрев, турбо-кулдаун, eDrive, таймер 0–100 и… | ID7 | проверено на машине | PolyForm NC |
| [Cluster Info](https://github.com/eroobeeroo/idrive7-cluster-info) | Небольшая панель до трёх живых значений поверх карты Waze в приборке или на HUD, плюс стрелки поворотников на HUD. | ID7 | проверено на машине | PolyForm NC |
| [Cluster Layouts](https://github.com/eroobeeroo/idrive7-cluster-info) | Своя раскладка на всю приборку: восемь вариантов, каждый в трёх наборах цветов и с тремя вариантами центра — показания, Waze поверх или штатный вид. | ID7 | проверено на машине | PolyForm NC |
| [Cluster Lyrics](https://github.com/NamelsMissing/mgu-apps) | Текст играющей песни на приборке и в HUD. | ID7 | не проверено | GPL-3.0 |
| [Cluster Metrics](https://github.com/chyiz/mgu-apps) | «Stock+» для приборки и HUD: штатные шкалы, карта и HUD остаются, но добавляются расход и живая мощность под скоростью, передача рядом с D, реальное… | ID7 | проверено на машине | GPL-3.0 |
| [Cluster Themes](https://github.com/bimmer-lab/apps) | Полностью перерисовывает приборку: 13 тем — GT3, M, M view, Sport, Vector, Minimal, Track, Drag (0–100), Rally (G-метр), Retro 80s, Cruise, Dyno,… | ID7 | проверено на машине | MIT |
| [Cluster Themes (Perea)](https://github.com/alexpereap/pereaperformance-idrive7-apps) | Темы приборки bimmer-lab с исправлением установки: та же GT3/M/Sport и остальные, плюс правка HmiMediaState на HMI_CID. | ID7 | не проверено | MIT |
| [Custom Cluster](https://github.com/NamelsMissing/mgu-apps) | Своя приборка из набора NamelsMissing: собственные раскладки и виджеты. | ID7 | не проверено | GPL-3.0 |
| [ETA Bar](https://github.com/arefahmad/idrive7-apps) | Время прибытия, остаток времени и дистанция из Apple Maps на нижней полосе приборки во время маршрута в CarPlay. | ID7 | не проверено | MIT |
| [Gear Cluster](https://github.com/sergshamiryan/mgu-gear-cluster) | Показывает передачу D1–D8 на приборке. | ID7 | не проверено | не указана |
| [HUD Widgets](https://github.com/bimmer-lab/apps) | Свои показания на лобовом стекле: передача, лампы переключения, наддув, температуры масла, ОЖ и впуска, G-метр и поездка — десять раскладок в… | ID7 | проверено на машине | MIT |
| [M Track Cluster](https://github.com/pinguinooo/idrive7-apps) | Крышка приборки в стиле M Track на Sport+: тахометр с брекетами, передача, боковые панели, лампы переключения. | ID7 | не проверено | MIT |
| [Maps on cluster](https://github.com/robertnisipeanu/idrive-apps) | Показывает карту CarPlay или Android Auto на приборной панели, по желанию — и на HUD. На поддерживаемых машинах включается сам после установки и… | ID7 | проверено на машине | GPL-3.0 |
| [MX Classic Cluster](https://github.com/cruzen991/Cluster) | Классические круглые шкалы поверх штатных: спидометр, тахометр с наддувом и температурой масла, окно передачи, три стиля и лампы переключения. | ID7 | не проверено | не указана |
| [Redline](https://github.com/cauliflowermossgrape/idrive7-apps) | Полноэкранный тахометр с лампами переключения, передачей, оценкой переключений и защитой от раскрутки на холодном моторе; HUD от @biscotit. | ID7/ID8 | проверено на машине | MIT |
| [Shift Lights](https://github.com/evangoyuk/mgu-store-apps) | Лампы переключения на приборке и HUD с настраиваемым порогом. | ID7 | не проверено | MIT |
| [Shift Lights (adam)](https://github.com/pinguinooo/idrive7-apps) | Лампы переключения на приборке и HUD с порогами по режимам движения и защитой холодного мотора. | ID7 | не проверено | MIT |
| [Speed Limit](https://github.com/hexlay/idrive7-custom-apps) | Знак ограничения скорости на лобовом стекле и на приборке — по офлайн-карте OpenStreetMap, без интернета и без карт BMW. | ID7 | только стенд/эмулятор | GPL-3.0 |
| [Turn View](https://github.com/IterioDev/car-apps) | Камера переднего вида в приборке, плюс карточка поворота и синие шевроны у поворота — из BMW-навигации, CarPlay или Android Auto. Камера показывается… | ID7/ID8 | проверено на машине | PolyForm Strict |
| [Waze Cards](https://github.com/noth4m4d/mgu-hamadstools) | Приложение `wzc_wazecards` из `noth4m4d/mgu-hamadstools`; описание в базе пока не написано. | ID7 | не проверено | GPL-3.0 |
| [Waze Cards service](https://github.com/noth4m4d/mgu-hamadstools) | Приложение `wazecard` из `noth4m4d/mgu-hamadstools`; описание в базе пока не написано. | ID7 | не проверено | GPL-3.0 |
| [Waze HUD](https://github.com/JustAnotherPU/waze-hud) | Стрелки Waze и карта на HUD и приборке от JustAnotherPU. | ID7 | не проверено | GPL-3.0 |
| [Waze HUD on cluster](https://github.com/JustAnotherPU/waze-hud) | Приложение `jap-waze-on-cluster` из `JustAnotherPU/waze-hud`; описание в базе пока не написано. | ID7 | не проверено | GPL-3.0 |
| [Waze on cluster (служба)](https://github.com/robertnisipeanu/idrive-apps) | Фоновый демон, который держит карту CarPlay/AA на приборке: его запускает приложение Maps on cluster. | ID7 | не проверено | GPL-3.0 |
| [Только важное](https://github.com/istt1899/x3) | Минималистичный HUD: на лобовом остаётся только то, что нужно в дороге. | ID7 | не проверено | не указана |

</details>

<details>
<summary><b>Диагностика и сервис</b> — 15</summary>

| Приложение | Что делает | HMI | Статус | Лицензия |
|---|---|---|---|---|
| [Battery & Electrical](https://github.com/DimonPrograms/dimonprograms-apps) | Электрика: напряжение 12 В, ток, заряд и здоровье АКБ — только чтение. | ID7 | не проверено | MIT |
| [Car Care](https://github.com/arefahmad/idrive7-apps) | Свои интервалы ТО по одометру машины: масло каждые 5 000 км, свечи, катушки, жидкости, фильтры — отдельно от штатного CBS. | ID7 | только стенд/эмулятор | MIT |
| [DPF Monitor](https://github.com/NamelsMissing/mgu-apps) | Сажевый фильтр дизеля: загрузка сажи, регенерации, интервалы и история, плюс живые данные по регенерации. | ID7 | не проверено | GPL-3.0 |
| [F44 Traffic Diag](https://github.com/benspa900/mon-vitals-idrive7) | Приложение `f44_traffic_diag` из `benspa900/mon-vitals-idrive7`; описание в базе пока не написано. | ID7 | не проверено | MIT |
| [Fault Scanner](https://github.com/cauliflowermossgrape/idrive7-apps) | Читает и стирает память ошибок во всех блоках управления машины, показывает активные сообщения Check Control. | ID7/ID8 | проверено на машине | MIT |
| [Fault Watch](https://github.com/arefahmad/idrive7-apps) | Фоновые сканирования памяти ошибок и таймлайн изменений: какая ошибка появилась, на какой скорости, передаче, оборотах и температуре. | ID7 | не проверено | MIT |
| [MGU Audio Diagnostics (read-only)](https://github.com/NamelsMissing/mgu-apps) | Приложение `mgu_audio_diagnostics` из `NamelsMissing/mgu-apps`; описание в базе пока не написано. | ID7 | не проверено | GPL-3.0 |
| [Misfire Watch](https://github.com/arefahmad/idrive7-apps) | Фоном пишет пропуски зажигания по каждому цилиндру за каждую поездку: обороты, скорость, передача и нагрузка в момент пропуска. | ID7 | не проверено | MIT |
| [Moonride streaming service](https://github.com/JustAnotherPU/moonride) | Приложение `jap-moonride` из `JustAnotherPU/moonride`; описание в базе пока не написано. | ID7 | не проверено | GPL-3.0 |
| [RideWatch service](https://github.com/JustAnotherPU/ridewatch) | Приложение `jap-ridewatch` из `JustAnotherPU/ridewatch`; описание в базе пока не написано. | ID7 | не проверено | GPL-3.0 |
| [Service](https://github.com/cauliflowermossgrape/idrive7-apps) | Сервисные интервалы из приборки: масло, тормоза, тормозная жидкость, vehicle check, инспекции — остаток по километрам и дате; сброс тормозной… | ID7 | не проверено | MIT |
| [Tire Setup](https://github.com/arefahmad/idrive7-apps) | Монитор давления в шинах человеческим языком: почему не проходит автодетект, список колёс, последний сброс, плюс действия шинного меню iDrive. | ID7 | не проверено | MIT |
| [Warm-Up](https://github.com/cauliflowermossgrape/idrive7-apps) | Калькулятор прогрева: время до «готов», безопасный лимит оборотов, турбо-кулдаун и счётчик холодных пусков. | ID7 | не проверено | MIT |
| [Здоровье X3](https://github.com/istt1899/x3) | Сводка состояния машины из набора istt1899: ошибки, сервис, ключевые параметры. | ID7 | не проверено | не указана |
| [Тёплый старт](https://github.com/istt1899/x3) | Подготовка машины к поездке: прогрев и климат по расписанию. | ID7 | не проверено | не указана |

</details>

<details>
<summary><b>Замеры и телеметрия</b> — 8</summary>

| Приложение | Что делает | HMI | Статус | Лицензия |
|---|---|---|---|---|
| [Brake Test](https://github.com/cauliflowermossgrape/idrive7-apps) | Тормозной путь 100–0 и 200–0, пиковое замедление и отслеживание фейдинга тормозов. | ID7 | проверено на машине | MIT |
| [Drag Timer](https://github.com/cauliflowermossgrape/idrive7-apps) | Таймер 0–100, 100–200 и 1/4 мили с сохранением лучших результатов. | ID7 | проверено на машине | MIT |
| [Drive Log](https://github.com/arefahmad/idrive7-apps) | Каждая поездка в фоне: дистанция, максимальная скорость, 0–60, пиковые g и температуры; калибруется по Dragy и потом считает 0–60 «как Dragy» без… | ID7 | не проверено | MIT |
| [Engine Config](https://github.com/cauliflowermossgrape/idrive7-apps) | Закрылок выпуска OEM / OPEN / CLOSE через штатную диагностику или по режиму движения; с BM3 или MHD — переключение карт, burbles, ASD и Max Cooling;… | ID7 | проверено на машине | MIT |
| [Exhaust Flap](https://github.com/DarkMuse1/idrive7-apps-ru) | Закрылок выпуска: открыть, закрыть, вернуть штатный режим. | ID7 | не проверено | MIT |
| [G-Force](https://github.com/cauliflowermossgrape/idrive7-apps) | Круг трения с огибающей сцепления, пиковые g по направлениям и рекорды сессии. | ID7 | проверено на машине | MIT |
| [Track Mode](https://github.com/DimonPrograms/dimonprograms-apps) | Лаптаймер: сектора, лучший круг и дельта к нему в реальном времени. | ID7 | не проверено | MIT |
| [Virtual Dyno](https://github.com/cauliflowermossgrape/idrive7-apps) | Кривая мощности и момента по одному полному разгону, с сохранением и сравнением с прошлыми. | ID7 | проверено на машине | MIT |

</details>

<details>
<summary><b>Данные с машины</b> — 11</summary>

| Приложение | Что делает | HMI | Статус | Лицензия |
|---|---|---|---|---|
| [Benspa Vitals](https://github.com/benspa900/mon-vitals-idrive7) | Личная приборка на базе M Vitals: те же группы двигателя и температур, но со своими экранами и демо-данными. | ID7 | не проверено | MIT |
| [Eco Coach](https://github.com/NamelsMissing/mgu-apps) | Тренажёр экономии: расход, советы по педали и оценка поездки. | ID7 | не проверено | GPL-3.0 |
| [eDrive](https://github.com/cauliflowermossgrape/idrive7-apps) | Реальный электро-запас хода, мощность батареи, ячейки, климат, SOH и энергия ВВ-батареи, журнал зарядок, 12 В батарея и виджет; на 48 В мягком… | ID7 | не проверено | MIT |
| [eDrive Live](https://github.com/eroobeeroo/idrive7-apps) | Делится зарядом, мощностью и температурой ВВ-батареи с кластерными приложениями: из него Cluster Layouts и Cluster Centre берут данные гибрида. | ID7 | не проверено | PolyForm NC |
| [Engine Vitals](https://github.com/pinguinooo/idrive7-apps) | Наддув, мощность, момент, передача и температуры с «перехватом» экрана до прогрева и вкладкой турбо-кулдауна. | ID7 | не проверено | MIT |
| [Flex Fuel](https://github.com/alexpereap/pereaperformance-idrive7-apps) | Этанол в баке на MHD-прошитом DME: две шкалы — сколько этанола использует прошивка и что показывает датчик, плюс калькулятор смешивания под целевую… | ID7 | не проверено | MIT |
| [Live Data](https://github.com/cauliflowermossgrape/idrive7-apps) | Read-only поток значений с машины и блоков, бортовой компьютер с расходом и стоимостью топлива, свои экраны приборов — один можно вывести виджетом. | ID7 | не проверено | MIT |
| [M Vitals](https://github.com/cauliflowermossgrape/idrive7-apps) | Приборка на экране: двигатель, температуры, впуск, топливо, зажигание, шины и шасси — готовыми группами. | ID7 | не проверено | MIT |
| [M-Copilot](https://github.com/hexlay/idrive7-custom-apps) | ИИ-штурман: отвечает на вопросы данными самой машины — живые значения, сообщения, сервисный лист, память ошибок с расшифровками BMW, быстрый опрос… | ID7 | не проверено | GPL-3.0 |
| [Transmission Config](https://github.com/cauliflowermossgrape/idrive7-apps) | Экспериментальный монитор ZF 8HP: живые данные, адаптации заполнения пакетов, карты переключений и история температур. | ID7 | не проверено | MIT |
| [Поездки и расходы](https://github.com/istt1899/x3) | Журнал поездок с расходом и стоимостью топлива. | ID7 | не проверено | не указана |

</details>

<details>
<summary><b>Музыка, видео, игры</b> — 22</summary>

| Приложение | Что делает | HMI | Статус | Лицензия |
|---|---|---|---|---|
| [Car Lyrics](https://github.com/arefahmad/idrive7-apps) | Полноэкранный синхронный текст песен для Apple Music через CarPlay, Bluetooth или USB, с обложкой альбома. | ID7 | не проверено | MIT |
| [Doodle Jump](https://github.com/kxrxh/doodle-jump-mgu) | Doodle Jump на экране головы. | ID7 | не проверено | MIT |
| [Doom](https://github.com/cauliflowermossgrape/idrive7-apps) | Doom (Freedoom: Phase 1) на экране iDrive: меню со всеми настройками, игра на весь экран, управление контроллером, BACK — выход в меню с сохранением. | ID7/ID8 | проверено на машине | MIT |
| [GameStation PCM Output](https://github.com/NamelsMissing/mgu-apps) | Приложение `mgu-gamestation-audio` из `NamelsMissing/mgu-apps`; описание в базе пока не написано. | ID7 | не проверено | GPL-3.0 |
| [GameStation Retro Cores](https://github.com/NamelsMissing/mgu-apps) | Приложение `mgu-gamestation-retro` из `NamelsMissing/mgu-apps`; описание в базе пока не написано. | ID7 | не проверено | GPL-3.0 |
| [Light Show](https://github.com/eroobeeroo/idrive7-apps) | Проигрывает световые сцены наружными фарами и подсветкой через ламповые тесты блока кузова. | ID7 | не проверено | PolyForm NC |
| [M Arcade](https://github.com/iAbadia/idrive-games) | Аркада под iDrive: 2048 с анимацией, сохранением и рекордами. | ID7 | не проверено | GPL-3.0 |
| [MGU GameStation](https://github.com/NamelsMissing/mgu-apps) | Ретро-игровая станция: запуск эмуляторов на голове, управление штурвалом и геймпадом. | ID7 | не проверено | GPL-3.0 |
| [MGU Video Hub](https://github.com/NamelsMissing/mgu-apps) | Видеохаб: локальные файлы и сетевые потоки на центральном экране. | ID7 | не проверено | GPL-3.0 |
| [Moonride](https://github.com/JustAnotherPU/moonride) | Moonlight-стриминг игр с ПК на экран головы, со звуком машины и USB-геймпадами. | ID7 | не проверено | GPL-3.0 |
| [Parked Games](https://github.com/MaxxxFoka/IDRIVE7GAMES) | Восемь игр в одном приложении: Lane Runner, Paddle Duel, Canyon Glide, Rev Keeper, Brick Breaker, Block Drop, Sketchpad и шахматы. | ID7 | не проверено | MIT |
| [RideTube](https://github.com/pinguinooo/idrive7-apps) | Неофициальный YouTube-клиент: вход по TV-коду, подписки, Watch later; на ходу переключается в режим подкаста. | ID7 | не проверено | MIT |
| [RUTUBE](https://github.com/istt1899/x3) | Клиент RUTUBE из набора istt1899 (X3). | ID7 | не проверено | не указана |
| [Spotify](https://github.com/hexlay/idrive7-custom-apps) | Spotify Connect на центральном экране: паринг QR-кодом с телефона, очередь, лайки, переключение между устройствами Spotify. | ID7 | не проверено | GPL-3.0-or-later |
| [Vizualyse Steam](https://github.com/Vizualyse/idrive-apps) | Стриминг Steam-игр и трансляция телефона на приборку, HUD или центральный экран. | ID7 | не проверено | GPL-3.0 |
| [VK Видео](https://github.com/istt1899/x3) | Клиент VK Видео из набора istt1899. | ID7 | не проверено | не указана |
| [YouTube Checks](https://github.com/Drake1804/bube-releases) | Приложение `drake1804_checks` из `Drake1804/bube-releases`; описание в базе пока не написано. | ID7 | не проверено | GPL-3.0 |
| [YouTube Checks helper](https://github.com/Drake1804/bube-releases) | Приложение `drake1804-checks` из `Drake1804/bube-releases`; описание в базе пока не написано. | ID7 | не проверено | GPL-3.0 |
| [YouTube player](https://github.com/Drake1804/bube-releases) | Приложение `drake1804-ytplay` из `Drake1804/bube-releases`; описание в базе пока не написано. | ID7 | не проверено | GPL-3.0 |
| [YouTube player](https://github.com/Drake1804/bube-releases) | Личный YouTube-плеер для головы: поиск и воспроизведение через свой сервис. | ID7 | не проверено | GPL-3.0 |
| [Нарды](https://github.com/mistergahan/mgu-backgammon) | Длинные и короткие нарды: два игрока или против компьютера. | ID7 | не проверено | GPL-3.0 |
| [Тетрис](https://github.com/mistergahan/mgu-backgammon) | Тетрис под штурвал iDrive. | ID7 | не проверено | GPL-3.0 |

</details>

<details>
<summary><b>Комфорт и салон</b> — 9</summary>

| Приложение | Что делает | HMI | Статус | Лицензия |
|---|---|---|---|---|
| [Ambient (aref)](https://github.com/arefahmad/idrive7-apps) | Подсветка салона из набора arefahmad: цвет и режимы. | ID7 | не проверено | MIT |
| [Ambient config](https://github.com/cauliflowermossgrape/idrive7-apps) | Любой цвет подсветки салона, анимации и отдельный «вид» под каждый режим движения. | ID7 | не проверено | MIT |
| [G21 Ambient](https://github.com/NamelsMissing/mgu-apps) | Подсветка салона для G21: цвет и режимы, привязанные к кузову. | ID7 | не проверено | GPL-3.0 |
| [G21 Heating Comfort](https://github.com/NamelsMissing/mgu-apps) | Обогрев руля и сидений с экрана для G21. | ID7 | не проверено | GPL-3.0 |
| [Gentleman](https://github.com/evangoyuk/mgu-store-apps) | Джентльмен-функция: пассажирское сиденье отъезжает назад и возвращается по команде. | ID7 | не проверено | MIT |
| [Light Flasher](https://github.com/NamelsMissing/mgu-apps) | Приложение `light_flasher` из `NamelsMissing/mgu-apps`; описание в базе пока не написано. | ID7 | не проверено | GPL-3.0 |
| [Seats](https://github.com/IterioDev/car-apps) | Движение сидений водителя и пассажира с центрального экрана, в том числе на ходу: каждое сиденье сбоку со своими кнопками, по три памяти на сиденье,… | ID7/ID8 | проверено на машине | PolyForm Strict |
| [Start Climate](https://github.com/arefahmad/idrive7-apps) | Прогрев и климат с экрана: запуск подготовки салона перед поездкой. | ID7 | не проверено | MIT |
| [Студия света](https://github.com/istt1899/x3) | Редактор подсветки: сцены и цвета по зонам. | ID7 | не проверено | не указана |

</details>

<details>
<summary><b>Система и сеть</b> — 20</summary>

| Приложение | Что делает | HMI | Статус | Лицензия |
|---|---|---|---|---|
| [Active Sound](https://github.com/NamelsMissing/mgu-apps) | Приложение `active_sound` из `NamelsMissing/mgu-apps`; описание в базе пока не написано. | ID7 | не проверено | GPL-3.0 |
| [AirPlay](https://github.com/noth4m4d/mgu-hamadstools) | Приложение `apm_airplay` из `noth4m4d/mgu-hamadstools`; описание в базе пока не написано. | ID7 | не проверено | GPL-3.0 |
| [AirPlay receiver](https://github.com/noth4m4d/mgu-hamadstools) | Приложение `airplay-rx` из `noth4m4d/mgu-hamadstools`; описание в базе пока не написано. | ID7 | не проверено | GPL-3.0 |
| [Car Explorer](https://github.com/arefahmad/idrive7-apps) | Ищет службы головы за функцией — подсветка, маршрут, GPS, климат — и показывает, что каждая умеет. | ID7 | не проверено | MIT |
| [CarPlay Map Mirror](https://github.com/Impossible43/vlad-mgu-apps) | Приложение `vlad_carplay_mirror` из `Impossible43/vlad-mgu-apps`; описание в базе пока не написано. | ID7 | не проверено | не указана |
| [Cluster renderer](https://github.com/robertnisipeanu/idrive-apps) | Общий рендерер приборки и HUD: через него рисуют карты, темы, камеры и виджеты. | ID7 | не проверено | GPL-3.0 |
| [Equalizer DSP](https://github.com/NamelsMissing/mgu-apps) | Эквалайзер: правка АЧХ звука головы через DSP. | ID7 | не проверено | GPL-3.0 |
| [iDrive Monitor](https://github.com/JustAnotherPU/mgu-apps) | Монитор самой головы: свободная память, история нагрузки, каждый процесс и приложение с потреблением RAM и CPU. | ID7 | проверено на машине | MIT |
| [Jap-Cams](https://github.com/JustAnotherPU/ridewatch) | Приложение `jap-cams` из `JustAnotherPU/ridewatch`; описание в базе пока не написано. | ID7 | не проверено | GPL-3.0 |
| [Jap-Node22](https://github.com/pinguinooo/idrive7-apps) | Приложение `jap-node22` из `pinguinooo/idrive7-apps`; описание в базе пока не написано. | ID7 | не проверено | MIT |
| [Jap-Tailscale](https://github.com/JustAnotherPU/mgu-apps) | Приложение `jap-tailscale` из `JustAnotherPU/mgu-apps`; описание в базе пока не написано. | ID7 | не проверено | MIT |
| [MGU Browser](https://github.com/pllanaio/mgu-browser) | Экспериментальный Chromium с навигацией штурвалом и вкладками. | ID7 | не проверено | MIT |
| [Phone Terminal](https://github.com/NamelsMissing/mgu-apps) | Терминал на голове: подключение к машине с телефона и вывод команд в реальном времени. | ID7 | не проверено | GPL-3.0 |
| [RideWatch](https://github.com/JustAnotherPU/ridewatch) | Камеры дома (UniFi Protect или любой RTSP) на центральном экране. | ID7 | не проверено | GPL-3.0 |
| [System Monitor](https://github.com/hexlay/idrive7-system-monitor) | Что занимает память и процессор головы: свободная RAM, история нагрузки и каждый процесс с потреблением. | ID7 | не проверено | GPL-3.0 |
| [Vlad-Carplay-Mirror](https://github.com/Impossible43/vlad-mgu-apps) | Приложение `vlad-carplay-mirror` из `Impossible43/vlad-mgu-apps`; описание в базе пока не написано. | ID7 | не проверено | не указана |
| [wireproxy](https://github.com/JustAnotherPU/mgu-apps) | Приложение `jap-wireproxy` из `JustAnotherPU/mgu-apps`; описание в базе пока не написано. | ID7 | не проверено | MIT |
| [X3 Home bridge](https://github.com/istt1899/x3) | Служебный мост между головой и домашним сервером для X3 ↔ Дом. | ID7 | не проверено | не указана |
| [Сервис камер Атлас](https://github.com/istt1899/x3) | Приложение `marku-kaluga-cameras` из `istt1899/x3`; описание в базе пока не написано. | ID7 | не проверено | не указана |
| [Яндекс Стрелка](https://github.com/istt1899/x3) | Офлайн-предупреждения о камерах по Калужской области. | ID7 | не проверено | не указана |

</details>

<details>
<summary><b>Прочее</b> — 9</summary>

| Приложение | Что делает | HMI | Статус | Лицензия |
|---|---|---|---|---|
| [Aref Apps](https://github.com/arefahmad/idrive7-apps) | Служебная оболочка набора arefahmad — общий экран для его приложений. | ID7 | не проверено | MIT |
| [Aref Carwatch](https://github.com/arefahmad/idrive7-apps) | Приложение `aref_carwatch` из `arefahmad/idrive7-apps`; описание в базе пока не написано. | ID7 | не проверено | MIT |
| [Bimmer Code](https://github.com/istt1899/x3) | Кодирование функций X3 из машины: список опций и их включение. | ID7 | не проверено | не указана |
| [GIF Home](https://github.com/NamelsMissing/mgu-apps) | Приложение `gif_home` из `NamelsMissing/mgu-apps`; описание в базе пока не написано. | ID7 | не проверено | GPL-3.0 |
| [Mgu Unified](https://github.com/DarkMuse1/idrive7-apps-ru) | Приложение `mgu_unified` из `DarkMuse1/idrive7-apps-ru`; описание в базе пока не написано. | ID7 | не проверено | MIT |
| [Oap-Driverecorder-Next](https://github.com/DarkMuse1/idrive7-apps-ru) | Приложение `oap-driverecorder-next` из `DarkMuse1/idrive7-apps-ru`; описание в базе пока не написано. | ID7 | не проверено | MIT |
| [RideWatch](https://github.com/JustAnotherPU/ridewatch) | Приложение `jap_ridewatch` из `JustAnotherPU/ridewatch`; описание в базе пока не написано. | ID7 | не проверено | GPL-3.0 |
| [Robertn Store](https://github.com/kern4466/mgu-store-ua) | Приложение `robertn_store` из `kern4466/mgu-store-ua`; описание в базе пока не написано. | ID7 | не проверено | GPL-3.0 |
| [X3 ↔ Дом](https://github.com/istt1899/x3) | Связка машины с умным домом: события машины и команды дому. | ID7 | не проверено | не указана |

</details>

<details>
<summary><b>Как это выглядит</b> — 38 приложений со скриншотами</summary>

**Ambient config**

![Ambient config](screens/ambient_config/01.png)

**Brake Test**

![Brake Test](screens/brake_test/01.webp)

**Car Care**

![Car Care](screens/aref_carcare/01.png)

**Car Explorer**

![Car Explorer](screens/aref_explorer/01.png)

**Car Lyrics**

![Car Lyrics](screens/aref_carlyrics/01.png)

**Cluster Centre**

![Cluster Centre](screens/cluster_centre/01.png)

**Cluster Layouts**

![Cluster Layouts](screens/cluster_layouts/01.png)

**Cluster Metrics**

![Cluster Metrics](screens/cluster_metrics/01.jpg)

**Cluster Themes**

![Cluster Themes](screens/cluster_themes/01.png)

**Cluster Themes (Perea)**

![Cluster Themes (Perea)](screens/perea_cluster_themes/01.png)

**Doom**

![Doom](screens/doom/01.png)

**Drag Timer**

![Drag Timer](screens/draggy/01.webp)

**Drive Log**

![Drive Log](screens/aref_drivelog/01.png)

**eDrive**

![eDrive](screens/edrive/01.png)

**eDrive Live**

![eDrive Live](screens/edrive2/01.png)

**Engine Config**

![Engine Config](screens/live_adjustments/01.png)

**Fault Scanner**

![Fault Scanner](screens/dtc_scanner/01.png)

**Fault Watch**

![Fault Watch](screens/aref_faultwatch/01.png)

**Flex Fuel**

![Flex Fuel](screens/perea_mhd_flex/01.png)

**G-Force**

![G-Force](screens/gforce/01.webp)

**HUD Widgets**

![HUD Widgets](screens/idrive_hud_widgets/01.png)

**Live Data**

![Live Data](screens/live_data/01.png)

**M Arcade**

![M Arcade](screens/iabadia_m_arcade/01.webp)

**M-Copilot**

![M-Copilot](screens/m_copilot/01.png)

**Maps on cluster**

![Maps on cluster](screens/robertn_waze_cluster/01.jpg)

**Misfire Watch**

![Misfire Watch](screens/aref_misfire/01.png)

**Parked Games**

![Parked Games](screens/parked_games/01.png)

**Redline**

![Redline](screens/redline/02.png)

**Seats**

![Seats](screens/iteriodev_seats/01.png)

**Service**

![Service](screens/service/01.png)

**Shift Lights (adam)**

![Shift Lights (adam)](screens/adam_shiftlights/01.png)

**Speed Limit**

![Speed Limit](screens/speed_limit/01.png)

**Spotify**

![Spotify](screens/spotify/01.png)

**System Monitor**

![System Monitor](screens/sys_monitor/01.png)

**Transmission Config**

![Transmission Config](screens/zf8hp/01.png)

**Turn View**

![Turn View](screens/iteriodev_turnview/01.png)

**Virtual Dyno**

![Virtual Dyno](screens/dyno/01.png)

**Warm-Up**

![Warm-Up](screens/warmup/01.webp)

</details>

<details>
<summary><b>Копии и служебные компоненты</b> — 41</summary>

Копии чужих приложений под своим id и служебные процессы, у которых нет своего экрана. Ставятся автоматически вместе с приложением; отдельная плитка им не нужна.

- **Active Sound PCM Output** — `mgu-sound-pcm` · Служебный компонент набора `NamelsMissing/mgu-apps`: отдельной плитки нет, нужен приложению, которое без него…
- **Active Sound Phone Port** — `mgu-sound-net` · Служебный компонент набора `NamelsMissing/mgu-apps`: отдельной плитки нет, нужен приложению, которое без него…
- **Aurelm Apex Chase** — `aurelm_apex_chase` · Копия приложения «apex chase» в наборе aurelmarius: те же экраны, но со своими правками автора набора.
- **Aurelm Blackjack** — `aurelm_blackjack` · Копия приложения «blackjack» в наборе aurelmarius: те же экраны, но со своими правками автора набора.
- **Aurelm Engine Care** — `aurelm_engine_care` · Копия приложения «engine care» в наборе aurelmarius: те же экраны, но со своими правками автора набора.
- **Aurelm Hybrid Cost** — `aurelm_hybrid_cost` · Копия приложения «hybrid cost» в наборе aurelmarius: те же экраны, но со своими правками автора набора.
- **Aurelm Lap Record** — `aurelm_lap_record` · Копия приложения «lap record» в наборе aurelmarius: те же экраны, но со своими правками автора набора.
- **Aurelm Lucky Sevens** — `aurelm_lucky_sevens` · Копия приложения «lucky sevens» в наборе aurelmarius: те же экраны, но со своими правками автора набора.
- **Aurelm Myairplay** — `aurelm_myairplay` · Копия приложения «myairplay» в наборе aurelmarius: те же экраны, но со своими правками автора набора.
- **Aurelm Pinball** — `aurelm_pinball` · Копия приложения «pinball» в наборе aurelmarius: те же экраны, но со своими правками автора набора.
- **Aurelm Pit Wall** — `aurelm_pit_wall` · Копия приложения «pit wall» в наборе aurelmarius: те же экраны, но со своими правками автора набора.
- **Aurelm Ridge Duel** — `aurelm_ridge_duel` · Копия приложения «ridge duel» в наборе aurelmarius: те же экраны, но со своими правками автора набора.
- **Aurelm Snake** — `aurelm_snake` · Копия приложения «snake» в наборе aurelmarius: те же экраны, но со своими правками автора набора.
- **Aurelm Solitaire** — `aurelm_solitaire` · Копия приложения «solitaire» в наборе aurelmarius: те же экраны, но со своими правками автора набора.
- **Aurelm Speed Camera Warning** — `aurelm_speed_camera_warning` · Копия приложения «speed camera warning» в наборе aurelmarius: те же экраны, но со своими правками автора…
- **Aurelm Street Siege** — `aurelm_street_siege` · Копия приложения «street siege» в наборе aurelmarius: те же экраны, но со своими правками автора набора.
- **Aurelm Track Defender** — `aurelm_track_defender` · Копия приложения «track defender» в наборе aurelmarius: те же экраны, но со своими правками автора набора.
- **Aurelm Tvhplayer** — `aurelm_tvhplayer` · Копия приложения «tvhplayer» в наборе aurelmarius: те же экраны, но со своими правками автора набора.
- **Aurelm Wheel Heat** — `aurelm_wheel_heat` · Копия приложения «wheel heat» в наборе aurelmarius: те же экраны, но со своими правками автора набора.
- **Dimon Brake Test** — `dimon_brake_test` · Копия приложения «brake test» в наборе DimonPrograms: те же экраны, но со своими правками автора набора.
- **Dimon Car Vitals** — `dimon_car_vitals` · Копия приложения «car vitals» в наборе DimonPrograms: те же экраны, но со своими правками автора набора.
- **Dimon Doom** — `dimon_doom` · Копия приложения «doom» в наборе DimonPrograms: те же экраны, но со своими правками автора набора.
- **Dimon Draggy** — `dimon_draggy` · Копия приложения «draggy» в наборе DimonPrograms: те же экраны, но со своими правками автора набора.
- **Dimon Dtc Scanner** — `dimon_dtc_scanner` · Копия приложения «dtc scanner» в наборе DimonPrograms: те же экраны, но со своими правками автора набора.
- **Dimon Dyno** — `dimon_dyno` · Копия приложения «dyno» в наборе DimonPrograms: те же экраны, но со своими правками автора набора.
- **Dimon Edrive** — `dimon_edrive` · Копия приложения «edrive» в наборе DimonPrograms: те же экраны, но со своими правками автора набора.
- **Dimon Gforce** — `dimon_gforce` · Копия приложения «gforce» в наборе DimonPrograms: те же экраны, но со своими правками автора набора.
- **Dimon Live Adjustments** — `dimon_live_adjustments` · Копия приложения «live adjustments» в наборе DimonPrograms: те же экраны, но со своими правками автора набора.
- **Dimon Live Data** — `dimon_live_data` · Копия приложения «live data» в наборе DimonPrograms: те же экраны, но со своими правками автора набора.
- **Dimon Redline** — `dimon_redline` · Копия приложения «redline» в наборе DimonPrograms: те же экраны, но со своими правками автора набора.
- **Dimon Service** — `dimon_service` · Служебный компонент набора `DimonPrograms/dimonprograms-apps`: отдельной плитки нет, нужен приложению,…
- **Dimon Warmup** — `dimon_warmup` · Копия приложения «warmup» в наборе DimonPrograms: те же экраны, но со своими правками автора набора.
- **Dimon Zf8Hp** — `dimon_zf8hp` · Копия приложения «zf8hp» в наборе DimonPrograms: те же экраны, но со своими правками автора набора.
- **Equalizer PCM DSP** — `mgu-equalizer-dsp` · Служебный компонент набора `NamelsMissing/mgu-apps`: отдельной плитки нет, нужен приложению, которое без него…
- **F44-Hud-Bridge** — `f44-hud-bridge` · Служебный компонент набора `benspa900/mon-vitals-idrive7`: отдельной плитки нет, нужен приложению, которое…
- **GameStation Phone Port** — `mgu-game-net` · Служебный компонент набора `NamelsMissing/mgu-apps`: отдельной плитки нет, нужен приложению, которое без него…
- **GIF Home Network Bridge** — `mgu-gif-net` · Служебный компонент набора `NamelsMissing/mgu-apps`: отдельной плитки нет, нужен приложению, которое без него…
- **Jap-Ridetube-D** — `jap-ridetube-d` · Служебный компонент набора `pinguinooo/idrive7-apps`: отдельной плитки нет, нужен приложению, которое без…
- **Light Show Phone Port** — `mgu-light-net` · Служебный компонент набора `NamelsMissing/mgu-apps`: отдельной плитки нет, нужен приложению, которое без него…
- **Phone Terminal Bridge** — `mgu-phone-bridge` · Служебный компонент набора `NamelsMissing/mgu-apps`: отдельной плитки нет, нужен приложению, которое без него…
- **Video Hub Network Bridge** — `mgu-video-net` · Служебный компонент набора `NamelsMissing/mgu-apps`: отдельной плитки нет, нужен приложению, которое без него…

</details>

<details>
<summary><b>Правила базы</b></summary>

- В репозитории нет ни BMW SDK, ни собранных `javascript/app.js` — только карточки, описания, фото и ссылки.
- Версия фиксируется коммитом и sha256; «последняя» версия без пина в каталог не попадает.
- Лицензия указывается всегда; PolyForm Noncommercial/Strict и пакеты без исходников не зеркалируются.
- Статус «проверено на машине» ставится только после запуска на реальной голове.
- Скриншоты взяты из документации авторов и лежат локально в `screens/` — ссылки не умрут вместе с чужим репозиторием.

</details>
