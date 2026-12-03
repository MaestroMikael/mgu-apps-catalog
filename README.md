# Приложения для BMW MGU — база

Все известные сторонние приложения, которые запускаются на головных устройствах BMW MGU
(iDrive 7 / iDrive 8): что делает, чем уникально, где грабли, как выглядит и откуда ставится.

Репозиторий не публикует чужие пакеты. Он собирает карточки и ссылки: ставится всё из
оригинальных источников авторов (или из нашего каталога, где у приложения есть готовый пакет).

Приложений в базе: **33** · с готовым пакетом для установки: **2**

**Каталог как источник Store:** добавьте `https://raw.githubusercontent.com/MaestroMikael/mgu-apps-catalog/main/catalog.json`
(Store → Settings → Sources → Add source). В нём видны только те приложения, у которых есть
собранный пакет; остальные ставятся из источника автора — он указан в карточке.

## Приборка и HUD

| Приложение | Что делает | HMI | Статус | Лицензия |
|---|---|---|---|---|
| [Cluster Metrics](https://github.com/chyiz/mgu-apps) | «Stock+» для приборки и HUD: штатные шкалы, карта и HUD остаются, но добавляются расход и живая мощность под скоростью, передача рядом с D, реальное торможение колодками (отдельно от рекуперации), температуры по углам. | ID7 | проверено на машине | GPL-3.0 |
| [Cluster Themes](https://github.com/bimmer-lab/apps) | Полностью перерисовывает приборку: 13 тем — GT3, M, M view, Sport, Vector, Minimal, Track, Drag (0–100), Rally (G-метр), Retro 80s, Cruise, Dyno, Ribbon. Тема может следовать за кнопками SPORT / COMFORT / ECO PRO. | ID7 | проверено на машине | MIT |
| [Maps on cluster](https://github.com/robertnisipeanu/idrive-apps) | Показывает карту CarPlay или Android Auto на приборной панели, по желанию — и на HUD. На поддерживаемых машинах включается сам после установки и перезагрузки головы. | ID7 | проверено на машине | GPL-3.0 |
| [Redline](https://github.com/cauliflowermossgrape/idrive7-apps) | Полноэкранный тахометр с лампами переключения, передачей, оценкой переключений и защитой от раскрутки на холодном моторе; HUD от @biscotit. | ID7/ID8 | проверено на машине | MIT |
| [Turn View](https://github.com/IterioDev/car-apps) | Камера переднего вида в приборке, плюс карточка поворота и синие шевроны у поворота — из BMW-навигации, CarPlay или Android Auto. Камера показывается и без маршрута. | ID7/ID8 | проверено на машине | PolyForm Strict |

## Диагностика и сервис

| Приложение | Что делает | HMI | Статус | Лицензия |
|---|---|---|---|---|
| [Car Care](https://github.com/arefahmad/idrive7-apps) | Свои интервалы ТО по одометру машины: масло каждые 5 000 км, свечи, катушки, жидкости, фильтры — отдельно от штатного CBS. | ID7 | только стенд/эмулятор | MIT |
| [Fault Scanner](https://github.com/cauliflowermossgrape/idrive7-apps) | Читает и стирает память ошибок во всех блоках управления машины, показывает активные сообщения Check Control. | ID7/ID8 | проверено на машине | MIT |

## Музыка, видео, игры

| Приложение | Что делает | HMI | Статус | Лицензия |
|---|---|---|---|---|
| [Doom](https://github.com/cauliflowermossgrape/idrive7-apps) | Doom (Freedoom: Phase 1) на экране iDrive: меню со всеми настройками, игра на весь экран, управление контроллером, BACK — выход в меню с сохранением. | ID7/ID8 | проверено на машине | MIT |
| [Spotify](https://github.com/hexlay/idrive7-custom-apps) | Spotify Connect на центральном экране: паринг QR-кодом с телефона, очередь, лайки, переключение между устройствами Spotify. | ID7 | не проверено | GPL-3.0-or-later |

## Комфорт и салон

| Приложение | Что делает | HMI | Статус | Лицензия |
|---|---|---|---|---|
| [Seats](https://github.com/IterioDev/car-apps) | Движение сидений водителя и пассажира с центрального экрана, в том числе на ходу: каждое сиденье сбоку со своими кнопками, по три памяти на сиденье, «джентльмен-функция» и easy exit по открытию двери. | ID7/ID8 | проверено на машине | PolyForm Strict |

## Система и сеть

| Приложение | Что делает | HMI | Статус | Лицензия |
|---|---|---|---|---|
| [Cluster-Render](https://github.com/robertnisipeanu/idrive-apps) | Cluster-Render | ID7 | не проверено | GPL-3.0 |
| [iDrive Monitor](https://github.com/JustAnotherPU/mgu-apps) | Монитор самой головы: свободная память, история нагрузки, каждый процесс и приложение с потреблением RAM и CPU. | ID7 | проверено на машине | MIT |

## Прочее

| Приложение | Что делает | HMI | Статус | Лицензия |
|---|---|---|---|---|
| [Ambient Config](https://github.com/cauliflowermossgrape/idrive7-apps) | Ambient Config | ID7 | не проверено | MIT |
| [Brake Test](https://github.com/cauliflowermossgrape/idrive7-apps) | Brake Test | ID7 | не проверено | MIT |
| [Car Vitals](https://github.com/cauliflowermossgrape/idrive7-apps) | Car Vitals | ID7 | не проверено | MIT |
| [Cluster Centre](https://github.com/eroobeeroo/idrive7-cluster-info) | Cluster Centre | ID7 | не проверено | PolyForm NC |
| [Cluster Info](https://github.com/eroobeeroo/idrive7-cluster-info) | Cluster Info | ID7 | не проверено | PolyForm NC |
| [Cluster Layouts](https://github.com/eroobeeroo/idrive7-cluster-info) | Cluster Layouts | ID7 | не проверено | PolyForm NC |
| [Draggy](https://github.com/cauliflowermossgrape/idrive7-apps) | Draggy | ID7 | не проверено | MIT |
| [Dyno](https://github.com/cauliflowermossgrape/idrive7-apps) | Dyno | ID7 | не проверено | MIT |
| [Edrive](https://github.com/cauliflowermossgrape/idrive7-apps) | Edrive | ID7 | не проверено | MIT |
| [Edrive2](https://github.com/eroobeeroo/idrive7-apps) | Edrive2 | ID7 | не проверено | PolyForm NC |
| [Gforce](https://github.com/cauliflowermossgrape/idrive7-apps) | Gforce | ID7 | не проверено | MIT |
| [Idrive Hud Widgets](https://github.com/bimmer-lab/apps) | Idrive Hud Widgets | ID7 | не проверено | MIT |
| [Light Show](https://github.com/eroobeeroo/idrive7-apps) | Light Show | ID7 | не проверено | PolyForm NC |
| [Live Adjustments](https://github.com/cauliflowermossgrape/idrive7-apps) | Live Adjustments | ID7 | не проверено | MIT |
| [Live Data](https://github.com/cauliflowermossgrape/idrive7-apps) | Live Data | ID7 | не проверено | MIT |
| [M Copilot](https://github.com/hexlay/idrive7-custom-apps) | M Copilot | ID7 | не проверено | GPL-3.0 |
| [Service](https://github.com/cauliflowermossgrape/idrive7-apps) | Service | ID7 | не проверено | MIT |
| [Speed Limit](https://github.com/hexlay/idrive7-custom-apps) | Speed Limit | ID7 | не проверено | GPL-3.0 |
| [Sys Monitor](https://github.com/hexlay/idrive7-system-monitor) | Sys Monitor | ID7 | не проверено | GPL-3.0 |
| [Warmup](https://github.com/cauliflowermossgrape/idrive7-apps) | Warmup | ID7 | не проверено | MIT |
| [Zf8Hp](https://github.com/cauliflowermossgrape/idrive7-apps) | Zf8Hp | ID7 | не проверено | MIT |

## Как это выглядит

### Cluster Themes

![Cluster Themes](screens/bimmerlab_cluster_themes/01.png)

![Cluster Themes](screens/bimmerlab_cluster_themes/02.png)

![Cluster Themes](screens/bimmerlab_cluster_themes/03.png)

Умеет вставлять карту Waze внутрь темы (hosting, cluster-render ≥0.8.2) и работать одновременно с HUD-раскладкой (≥0.5.1).

### Spotify

![Spotify](screens/hexlay_spotify/01.png)

![Spotify](screens/hexlay_spotify/02.png)

Единственный способ управлять Spotify с головы без CarPlay — работает поверх любого источника звука.

### Cluster Metrics

![Cluster Metrics](screens/chyiz_cluster_metrics/01.jpg)

![Cluster Metrics](screens/chyiz_cluster_metrics/02.jpg)

Не заменяет приборку целиком, а вписывает данные в свободные места — можно держать штатный вид. Виджеты справа переключаются кнопкой BC на руле.

## Без готового пакета

Карточки есть, но пакет не собран — приложение ставится из источника автора
(ссылка в таблице выше):

- **Ambient Config** — `cauliflowermossgrape/idrive7-apps` (repo-tree, MIT)
- **Brake Test** — `cauliflowermossgrape/idrive7-apps` (repo-tree, MIT)
- **Car Vitals** — `cauliflowermossgrape/idrive7-apps` (repo-tree, MIT)
- **Doom** — `cauliflowermossgrape/idrive7-apps` (repo-tree, MIT)
- **Draggy** — `cauliflowermossgrape/idrive7-apps` (repo-tree, MIT)
- **Fault Scanner** — `cauliflowermossgrape/idrive7-apps` (repo-tree, MIT)
- **Dyno** — `cauliflowermossgrape/idrive7-apps` (repo-tree, MIT)
- **Edrive** — `cauliflowermossgrape/idrive7-apps` (repo-tree, MIT)
- **Gforce** — `cauliflowermossgrape/idrive7-apps` (repo-tree, MIT)
- **Live Adjustments** — `cauliflowermossgrape/idrive7-apps` (repo-tree, MIT)
- **Live Data** — `cauliflowermossgrape/idrive7-apps` (repo-tree, MIT)
- **Redline** — `cauliflowermossgrape/idrive7-apps` (repo-tree, MIT)
- **Service** — `cauliflowermossgrape/idrive7-apps` (repo-tree, MIT)
- **Warmup** — `cauliflowermossgrape/idrive7-apps` (repo-tree, MIT)
- **Zf8Hp** — `cauliflowermossgrape/idrive7-apps` (repo-tree, MIT)
- **Maps on cluster** — `robertnisipeanu/idrive-apps` (releases, GPL-3.0)
- **Seats** — `IterioDev/car-apps` (repo-tree, PolyForm Strict)
- **Turn View** — `IterioDev/car-apps` (repo-tree, PolyForm Strict)
- **Sys Monitor** — `hexlay/idrive7-system-monitor` (repo-tree, GPL-3.0)
- **Cluster Themes** — `bimmer-lab/apps` (repo-tree, MIT)
- **Idrive Hud Widgets** — `bimmer-lab/apps` (repo-tree, MIT)
- **Cluster Centre** — `eroobeeroo/idrive7-cluster-info` (repo-tree, PolyForm NC)
- **Cluster Info** — `eroobeeroo/idrive7-cluster-info` (repo-tree, PolyForm NC)
- **Cluster Layouts** — `eroobeeroo/idrive7-cluster-info` (repo-tree, PolyForm NC)
- **Edrive2** — `eroobeeroo/idrive7-apps` (repo-tree, PolyForm NC)
- **Light Show** — `eroobeeroo/idrive7-apps` (repo-tree, PolyForm NC)
- **M Copilot** — `hexlay/idrive7-custom-apps` (repo-tree, GPL-3.0)
- **Speed Limit** — `hexlay/idrive7-custom-apps` (repo-tree, GPL-3.0)
- **Spotify** — `hexlay/idrive7-custom-apps` (repo-tree, GPL-3.0-or-later)
- **Car Care** — `arefahmad/idrive7-apps` (repo-tree, MIT)
- **Cluster Metrics** — `chyiz/mgu-apps` (repo-tree, GPL-3.0)

## Правила базы

- В репозитории нет ни BMW SDK, ни собранных `javascript/app.js` — только карточки, описания и ссылки.
- Версия фиксируется коммитом и sha256; «последняя» версия без пина в каталог не попадает.
- Лицензия указывается всегда; PolyForm Noncommercial/Strict и «пакеты без исходников» не зеркалируются.
- Статус «проверено на машине» ставится только после запуска на реальной голове.
