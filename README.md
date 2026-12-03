# Приложения для BMW MGU — база

Все известные сторонние приложения, которые запускаются на головных устройствах BMW MGU
(iDrive 7 / iDrive 8): что делает, чем уникально, где грабли, как выглядит и откуда ставится.

Репозиторий не публикует чужие пакеты. Он собирает карточки и ссылки: ставится всё из
оригинальных источников авторов (или из нашего каталога, где у приложения есть готовый пакет).

Приложений в базе: **57** · с готовым пакетом для установки: **2**

**Каталог как источник Store:** добавьте `https://raw.githubusercontent.com/MaestroMikael/mgu-apps-catalog/main/catalog.json`
(Store → Settings → Sources → Add source). В нём видны только те приложения, у которых есть
собранный пакет; остальные ставятся из источника автора — он указан в карточке.

## Приборка и HUD

| Приложение | Что делает | HMI | Статус | Лицензия |
|---|---|---|---|---|
| [Cluster Centre](https://github.com/eroobeeroo/idrive7-cluster-info) | Штатная приборка остаётся, но её центр занимают страницы живых данных: температуры, топливо и наддув, прогрев, турбо-кулдаун, eDrive, таймер 0–100 и свои страницы. | ID7 | проверено на машине | PolyForm NC |
| [Cluster Info](https://github.com/eroobeeroo/idrive7-cluster-info) | Небольшая панель до трёх живых значений поверх карты Waze в приборке или на HUD, плюс стрелки поворотников на HUD. | ID7 | проверено на машине | PolyForm NC |
| [Cluster Layouts](https://github.com/eroobeeroo/idrive7-cluster-info) | Своя раскладка на всю приборку: восемь вариантов, каждый в трёх наборах цветов и с тремя вариантами центра — показания, Waze поверх или штатный вид. | ID7 | проверено на машине | PolyForm NC |
| [Cluster Metrics](https://github.com/chyiz/mgu-apps) | «Stock+» для приборки и HUD: штатные шкалы, карта и HUD остаются, но добавляются расход и живая мощность под скоростью, передача рядом с D, реальное торможение колодками (отдельно от рекуперации), температуры по углам. | ID7 | проверено на машине | GPL-3.0 |
| [Cluster Themes](https://github.com/bimmer-lab/apps) | Полностью перерисовывает приборку: 13 тем — GT3, M, M view, Sport, Vector, Minimal, Track, Drag (0–100), Rally (G-метр), Retro 80s, Cruise, Dyno, Ribbon. Тема может следовать за кнопками SPORT / COMFORT / ECO PRO. | ID7 | проверено на машине | MIT |
| [HUD Widgets](https://github.com/bimmer-lab/apps) | Свои показания на лобовом стекле: передача, лампы переключения, наддув, температуры масла, ОЖ и впуска, G-метр и поездка — десять раскладок в Classic, M и Night. | ID7 | проверено на машине | MIT |
| [Maps on cluster](https://github.com/robertnisipeanu/idrive-apps) | Показывает карту CarPlay или Android Auto на приборной панели, по желанию — и на HUD. На поддерживаемых машинах включается сам после установки и перезагрузки головы. | ID7 | проверено на машине | GPL-3.0 |
| [Redline](https://github.com/cauliflowermossgrape/idrive7-apps) | Полноэкранный тахометр с лампами переключения, передачей, оценкой переключений и защитой от раскрутки на холодном моторе; HUD от @biscotit. | ID7/ID8 | проверено на машине | MIT |
| [Speed Limit](https://github.com/hexlay/idrive7-custom-apps) | Знак ограничения скорости на лобовом стекле и на приборке — по офлайн-карте OpenStreetMap, без интернета и без карт BMW. | ID7 | только стенд/эмулятор | GPL-3.0 |
| [Turn View](https://github.com/IterioDev/car-apps) | Камера переднего вида в приборке, плюс карточка поворота и синие шевроны у поворота — из BMW-навигации, CarPlay или Android Auto. Камера показывается и без маршрута. | ID7/ID8 | проверено на машине | PolyForm Strict |

## Диагностика и сервис

| Приложение | Что делает | HMI | Статус | Лицензия |
|---|---|---|---|---|
| [Car Care](https://github.com/arefahmad/idrive7-apps) | Свои интервалы ТО по одометру машины: масло каждые 5 000 км, свечи, катушки, жидкости, фильтры — отдельно от штатного CBS. | ID7 | только стенд/эмулятор | MIT |
| [Fault Scanner](https://github.com/cauliflowermossgrape/idrive7-apps) | Читает и стирает память ошибок во всех блоках управления машины, показывает активные сообщения Check Control. | ID7/ID8 | проверено на машине | MIT |
| [Service](https://github.com/cauliflowermossgrape/idrive7-apps) | Сервисные интервалы из приборки: масло, тормоза, тормозная жидкость, vehicle check, инспекции — остаток по километрам и дате; сброс тормозной жидкости и vehicle check. | ID7 | не проверено | MIT |
| [Warm-Up](https://github.com/cauliflowermossgrape/idrive7-apps) | Калькулятор прогрева: время до «готов», безопасный лимит оборотов, турбо-кулдаун и счётчик холодных пусков. | ID7 | не проверено | MIT |

## Замеры и телеметрия

| Приложение | Что делает | HMI | Статус | Лицензия |
|---|---|---|---|---|
| [Brake Test](https://github.com/cauliflowermossgrape/idrive7-apps) | Тормозной путь 100–0 и 200–0, пиковое замедление и отслеживание фейдинга тормозов. | ID7 | проверено на машине | MIT |
| [Drag Timer](https://github.com/cauliflowermossgrape/idrive7-apps) | Таймер 0–100, 100–200 и 1/4 мили с сохранением лучших результатов. | ID7 | проверено на машине | MIT |
| [Engine Config](https://github.com/cauliflowermossgrape/idrive7-apps) | Закрылок выпуска OEM / OPEN / CLOSE через штатную диагностику или по режиму движения; с BM3 или MHD — переключение карт, burbles, ASD и Max Cooling; экспериментально — отключение xDrive. | ID7 | проверено на машине | MIT |
| [G-Force](https://github.com/cauliflowermossgrape/idrive7-apps) | Круг трения с огибающей сцепления, пиковые g по направлениям и рекорды сессии. | ID7 | проверено на машине | MIT |
| [Virtual Dyno](https://github.com/cauliflowermossgrape/idrive7-apps) | Кривая мощности и момента по одному полному разгону, с сохранением и сравнением с прошлыми. | ID7 | проверено на машине | MIT |

## Данные с машины

| Приложение | Что делает | HMI | Статус | Лицензия |
|---|---|---|---|---|
| [eDrive](https://github.com/cauliflowermossgrape/idrive7-apps) | Реальный электро-запас хода, мощность батареи, ячейки, климат, SOH и энергия ВВ-батареи, журнал зарядок, 12 В батарея и виджет; на 48 В мягком гибриде — его батарея и DC/DC. | ID7 | не проверено | MIT |
| [eDrive Live](https://github.com/eroobeeroo/idrive7-apps) | Делится зарядом, мощностью и температурой ВВ-батареи с кластерными приложениями: из него Cluster Layouts и Cluster Centre берут данные гибрида. | ID7 | не проверено | PolyForm NC |
| [Live Data](https://github.com/cauliflowermossgrape/idrive7-apps) | Read-only поток значений с машины и блоков, бортовой компьютер с расходом и стоимостью топлива, свои экраны приборов — один можно вывести виджетом. | ID7 | не проверено | MIT |
| [M Vitals](https://github.com/cauliflowermossgrape/idrive7-apps) | Приборка на экране: двигатель, температуры, впуск, топливо, зажигание, шины и шасси — готовыми группами. | ID7 | не проверено | MIT |
| [M-Copilot](https://github.com/hexlay/idrive7-custom-apps) | ИИ-штурман: отвечает на вопросы данными самой машины — живые значения, сообщения, сервисный лист, память ошибок с расшифровками BMW, быстрый опрос ЭБУ. | ID7 | не проверено | GPL-3.0 |
| [Transmission Config](https://github.com/cauliflowermossgrape/idrive7-apps) | Экспериментальный монитор ZF 8HP: живые данные, адаптации заполнения пакетов, карты переключений и история температур. | ID7 | не проверено | MIT |

## Музыка, видео, игры

| Приложение | Что делает | HMI | Статус | Лицензия |
|---|---|---|---|---|
| [Doom](https://github.com/cauliflowermossgrape/idrive7-apps) | Doom (Freedoom: Phase 1) на экране iDrive: меню со всеми настройками, игра на весь экран, управление контроллером, BACK — выход в меню с сохранением. | ID7/ID8 | проверено на машине | MIT |
| [Light Show](https://github.com/eroobeeroo/idrive7-apps) | Проигрывает световые сцены наружными фарами и подсветкой через ламповые тесты блока кузова. | ID7 | не проверено | PolyForm NC |
| [Spotify](https://github.com/hexlay/idrive7-custom-apps) | Spotify Connect на центральном экране: паринг QR-кодом с телефона, очередь, лайки, переключение между устройствами Spotify. | ID7 | не проверено | GPL-3.0-or-later |

## Комфорт и салон

| Приложение | Что делает | HMI | Статус | Лицензия |
|---|---|---|---|---|
| [Ambient config](https://github.com/cauliflowermossgrape/idrive7-apps) | Любой цвет подсветки салона, анимации и отдельный «вид» под каждый режим движения. | ID7 | не проверено | MIT |
| [Seats](https://github.com/IterioDev/car-apps) | Движение сидений водителя и пассажира с центрального экрана, в том числе на ходу: каждое сиденье сбоку со своими кнопками, по три памяти на сиденье, «джентльмен-функция» и easy exit по открытию двери. | ID7/ID8 | проверено на машине | PolyForm Strict |

## Система и сеть

| Приложение | Что делает | HMI | Статус | Лицензия |
|---|---|---|---|---|
| [Cluster renderer](https://github.com/robertnisipeanu/idrive-apps) | Общий рендерер приборки и HUD: через него рисуют карты, темы, камеры и виджеты. | ID7 | не проверено | GPL-3.0 |
| [iDrive Monitor](https://github.com/JustAnotherPU/mgu-apps) | Монитор самой головы: свободная память, история нагрузки, каждый процесс и приложение с потреблением RAM и CPU. | ID7 | проверено на машине | MIT |
| [System Monitor](https://github.com/hexlay/idrive7-system-monitor) | Что занимает память и процессор головы: свободная RAM, история нагрузки и каждый процесс с потреблением. | ID7 | не проверено | GPL-3.0 |

## Прочее

| Приложение | Что делает | HMI | Статус | Лицензия |
|---|---|---|---|---|
| [Active Sound](https://github.com/NamelsMissing/mgu-apps) | Active Sound | ID7 | не проверено | GPL-3.0 |
| [Active Sound PCM Output](https://github.com/NamelsMissing/mgu-apps) | Active Sound PCM Output | ID7 | не проверено | GPL-3.0 |
| [Active Sound Phone Port](https://github.com/NamelsMissing/mgu-apps) | Active Sound Phone Port | ID7 | не проверено | GPL-3.0 |
| [Cluster Lyrics](https://github.com/NamelsMissing/mgu-apps) | Cluster Lyrics | ID7 | не проверено | GPL-3.0 |
| [Custom Cluster](https://github.com/NamelsMissing/mgu-apps) | Custom Cluster | ID7 | не проверено | GPL-3.0 |
| [DPF Monitor](https://github.com/NamelsMissing/mgu-apps) | DPF Monitor | ID7 | не проверено | GPL-3.0 |
| [Eco Coach](https://github.com/NamelsMissing/mgu-apps) | Eco Coach | ID7 | не проверено | GPL-3.0 |
| [Equalizer DSP (experimental)](https://github.com/NamelsMissing/mgu-apps) | Equalizer DSP (experimental) | ID7 | не проверено | GPL-3.0 |
| [Equalizer PCM DSP](https://github.com/NamelsMissing/mgu-apps) | Equalizer PCM DSP | ID7 | не проверено | GPL-3.0 |
| [G21 Ambient](https://github.com/NamelsMissing/mgu-apps) | G21 Ambient | ID7 | не проверено | GPL-3.0 |
| [G21 Heating Comfort](https://github.com/NamelsMissing/mgu-apps) | G21 Heating Comfort | ID7 | не проверено | GPL-3.0 |
| [GameStation PCM Output](https://github.com/NamelsMissing/mgu-apps) | GameStation PCM Output | ID7 | не проверено | GPL-3.0 |
| [GameStation Phone Port](https://github.com/NamelsMissing/mgu-apps) | GameStation Phone Port | ID7 | не проверено | GPL-3.0 |
| [GameStation Retro Cores](https://github.com/NamelsMissing/mgu-apps) | GameStation Retro Cores | ID7 | не проверено | GPL-3.0 |
| [GIF Home](https://github.com/NamelsMissing/mgu-apps) | GIF Home | ID7 | не проверено | GPL-3.0 |
| [GIF Home Network Bridge](https://github.com/NamelsMissing/mgu-apps) | GIF Home Network Bridge | ID7 | не проверено | GPL-3.0 |
| [Light Flasher](https://github.com/NamelsMissing/mgu-apps) | Light Flasher | ID7 | не проверено | GPL-3.0 |
| [Light Show Phone Port](https://github.com/NamelsMissing/mgu-apps) | Light Show Phone Port | ID7 | не проверено | GPL-3.0 |
| [MGU Audio Diagnostics (read-only)](https://github.com/NamelsMissing/mgu-apps) | MGU Audio Diagnostics (read-only) | ID7 | не проверено | GPL-3.0 |
| [MGU GameStation](https://github.com/NamelsMissing/mgu-apps) | MGU GameStation | ID7 | не проверено | GPL-3.0 |
| [MGU Video Hub](https://github.com/NamelsMissing/mgu-apps) | MGU Video Hub | ID7 | не проверено | GPL-3.0 |
| [Phone Terminal](https://github.com/NamelsMissing/mgu-apps) | Phone Terminal | ID7 | не проверено | GPL-3.0 |
| [Phone Terminal Bridge](https://github.com/NamelsMissing/mgu-apps) | Phone Terminal Bridge | ID7 | не проверено | GPL-3.0 |
| [Video Hub Network Bridge](https://github.com/NamelsMissing/mgu-apps) | Video Hub Network Bridge | ID7 | не проверено | GPL-3.0 |

## Как это выглядит

### Cluster Themes

![Cluster Themes](screens/cluster_themes/01.png)

![Cluster Themes](screens/cluster_themes/02.png)

![Cluster Themes](screens/cluster_themes/03.png)

Умеет вставлять карту Waze внутрь темы (hosting, cluster-render ≥0.8.2) и работать одновременно с HUD-раскладкой (≥0.5.1).

### Spotify

![Spotify](screens/spotify/01.png)

![Spotify](screens/spotify/02.png)

Единственный способ управлять Spotify с головы без CarPlay — работает поверх любого источника звука.

### Cluster Metrics

![Cluster Metrics](screens/cluster_metrics/01.jpg)

![Cluster Metrics](screens/cluster_metrics/02.jpg)

Не заменяет приборку целиком, а вписывает данные в свободные места — можно держать штатный вид. Виджеты справа переключаются кнопкой BC на руле.

## Без готового пакета

Карточки есть, но пакет не собран — приложение ставится из источника автора
(ссылка в таблице выше):

- **Ambient config** — `cauliflowermossgrape/idrive7-apps` (repo-tree, MIT)
- **Brake Test** — `cauliflowermossgrape/idrive7-apps` (repo-tree, MIT)
- **M Vitals** — `cauliflowermossgrape/idrive7-apps` (repo-tree, MIT)
- **Doom** — `cauliflowermossgrape/idrive7-apps` (repo-tree, MIT)
- **Drag Timer** — `cauliflowermossgrape/idrive7-apps` (repo-tree, MIT)
- **Fault Scanner** — `cauliflowermossgrape/idrive7-apps` (repo-tree, MIT)
- **Virtual Dyno** — `cauliflowermossgrape/idrive7-apps` (repo-tree, MIT)
- **eDrive** — `cauliflowermossgrape/idrive7-apps` (repo-tree, MIT)
- **G-Force** — `cauliflowermossgrape/idrive7-apps` (repo-tree, MIT)
- **Engine Config** — `cauliflowermossgrape/idrive7-apps` (repo-tree, MIT)
- **Live Data** — `cauliflowermossgrape/idrive7-apps` (repo-tree, MIT)
- **Redline** — `cauliflowermossgrape/idrive7-apps` (repo-tree, MIT)
- **Service** — `cauliflowermossgrape/idrive7-apps` (repo-tree, MIT)
- **Warm-Up** — `cauliflowermossgrape/idrive7-apps` (repo-tree, MIT)
- **Transmission Config** — `cauliflowermossgrape/idrive7-apps` (repo-tree, MIT)
- **Maps on cluster** — `robertnisipeanu/idrive-apps` (releases, GPL-3.0)
- **Seats** — `IterioDev/car-apps` (repo-tree, PolyForm Strict)
- **Turn View** — `IterioDev/car-apps` (repo-tree, PolyForm Strict)
- **System Monitor** — `hexlay/idrive7-system-monitor` (repo-tree, GPL-3.0)
- **Cluster Themes** — `bimmer-lab/apps` (repo-tree, MIT)
- **HUD Widgets** — `bimmer-lab/apps` (repo-tree, MIT)
- **Cluster Centre** — `eroobeeroo/idrive7-cluster-info` (repo-tree, PolyForm NC)
- **Cluster Info** — `eroobeeroo/idrive7-cluster-info` (repo-tree, PolyForm NC)
- **Cluster Layouts** — `eroobeeroo/idrive7-cluster-info` (repo-tree, PolyForm NC)
- **eDrive Live** — `eroobeeroo/idrive7-apps` (repo-tree, PolyForm NC)
- **Light Show** — `eroobeeroo/idrive7-apps` (repo-tree, PolyForm NC)
- **M-Copilot** — `hexlay/idrive7-custom-apps` (repo-tree, GPL-3.0)
- **Speed Limit** — `hexlay/idrive7-custom-apps` (repo-tree, GPL-3.0)
- **Spotify** — `hexlay/idrive7-custom-apps` (repo-tree, GPL-3.0-or-later)
- **Car Care** — `arefahmad/idrive7-apps` (repo-tree, MIT)
- **Active Sound** — `NamelsMissing/mgu-apps` (repo-tree, GPL-3.0)
- **Cluster Lyrics** — `NamelsMissing/mgu-apps` (repo-tree, GPL-3.0)
- **Custom Cluster** — `NamelsMissing/mgu-apps` (repo-tree, GPL-3.0)
- **DPF Monitor** — `NamelsMissing/mgu-apps` (repo-tree, GPL-3.0)
- **Eco Coach** — `NamelsMissing/mgu-apps` (repo-tree, GPL-3.0)
- **Equalizer DSP (experimental)** — `NamelsMissing/mgu-apps` (repo-tree, GPL-3.0)
- **G21 Ambient** — `NamelsMissing/mgu-apps` (repo-tree, GPL-3.0)
- **G21 Heating Comfort** — `NamelsMissing/mgu-apps` (repo-tree, GPL-3.0)
- **GIF Home** — `NamelsMissing/mgu-apps` (repo-tree, GPL-3.0)
- **Light Flasher** — `NamelsMissing/mgu-apps` (repo-tree, GPL-3.0)
- **Equalizer PCM DSP** — `NamelsMissing/mgu-apps` (repo-tree, GPL-3.0)
- **GameStation Phone Port** — `NamelsMissing/mgu-apps` (repo-tree, GPL-3.0)
- **GameStation PCM Output** — `NamelsMissing/mgu-apps` (repo-tree, GPL-3.0)
- **GameStation Retro Cores** — `NamelsMissing/mgu-apps` (repo-tree, GPL-3.0)
- **GIF Home Network Bridge** — `NamelsMissing/mgu-apps` (repo-tree, GPL-3.0)
- **Light Show Phone Port** — `NamelsMissing/mgu-apps` (repo-tree, GPL-3.0)
- **Phone Terminal Bridge** — `NamelsMissing/mgu-apps` (repo-tree, GPL-3.0)
- **Active Sound Phone Port** — `NamelsMissing/mgu-apps` (repo-tree, GPL-3.0)
- **Active Sound PCM Output** — `NamelsMissing/mgu-apps` (repo-tree, GPL-3.0)
- **Video Hub Network Bridge** — `NamelsMissing/mgu-apps` (repo-tree, GPL-3.0)
- **MGU Audio Diagnostics (read-only)** — `NamelsMissing/mgu-apps` (repo-tree, GPL-3.0)
- **MGU GameStation** — `NamelsMissing/mgu-apps` (repo-tree, GPL-3.0)
- **Phone Terminal** — `NamelsMissing/mgu-apps` (repo-tree, GPL-3.0)
- **MGU Video Hub** — `NamelsMissing/mgu-apps` (repo-tree, GPL-3.0)
- **Cluster Metrics** — `chyiz/mgu-apps` (repo-tree, GPL-3.0)

## Правила базы

- В репозитории нет ни BMW SDK, ни собранных `javascript/app.js` — только карточки, описания и ссылки.
- Версия фиксируется коммитом и sha256; «последняя» версия без пина в каталог не попадает.
- Лицензия указывается всегда; PolyForm Noncommercial/Strict и «пакеты без исходников» не зеркалируются.
- Статус «проверено на машине» ставится только после запуска на реальной голове.
