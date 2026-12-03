# Приложения для BMW MGU — база

Все известные сторонние приложения, которые запускаются на головных устройствах BMW MGU
(iDrive 7 / iDrive 8): что делает, чем уникально, где грабли, как выглядит и откуда ставится.

Репозиторий не публикует чужие пакеты. Он собирает карточки и ссылки: ставится всё из
оригинальных источников авторов (или из нашего каталога, где у приложения есть готовый пакет).

Приложений в базе: **161** · с готовым пакетом для установки: **36**

**Каталог как источник Store:** добавьте `https://raw.githubusercontent.com/MaestroMikael/mgu-apps-catalog/main/catalog.json`
(Store → Settings → Sources → Add source). В нём видны только те приложения, у которых есть
собранный пакет; остальные ставятся из источника автора — он указан в карточке.

## Приборка и HUD

| Приложение | Что делает | HMI | Статус | Лицензия |
|---|---|---|---|---|
| [Aref HUD](https://github.com/arefahmad/idrive7-apps) | Свои показания на лобовом стекле из набора arefahmad. | ID7 | не проверено | MIT |
| [Cluster Centre](https://github.com/eroobeeroo/idrive7-cluster-info) | Штатная приборка остаётся, но её центр занимают страницы живых данных: температуры, топливо и наддув, прогрев, турбо-кулдаун, eDrive, таймер 0–100 и свои страницы. | ID7 | проверено на машине | PolyForm NC |
| [Cluster Info](https://github.com/eroobeeroo/idrive7-cluster-info) | Небольшая панель до трёх живых значений поверх карты Waze в приборке или на HUD, плюс стрелки поворотников на HUD. | ID7 | проверено на машине | PolyForm NC |
| [Cluster Layouts](https://github.com/eroobeeroo/idrive7-cluster-info) | Своя раскладка на всю приборку: восемь вариантов, каждый в трёх наборах цветов и с тремя вариантами центра — показания, Waze поверх или штатный вид. | ID7 | проверено на машине | PolyForm NC |
| [Cluster Lyrics](https://github.com/NamelsMissing/mgu-apps) | Текст играющей песни на приборке и в HUD. | ID7 | не проверено | GPL-3.0 |
| [Cluster Metrics](https://github.com/chyiz/mgu-apps) | «Stock+» для приборки и HUD: штатные шкалы, карта и HUD остаются, но добавляются расход и живая мощность под скоростью, передача рядом с D, реальное торможение колодками (отдельно от рекуперации), температуры по углам. | ID7 | проверено на машине | GPL-3.0 |
| [Cluster Themes](https://github.com/bimmer-lab/apps) | Полностью перерисовывает приборку: 13 тем — GT3, M, M view, Sport, Vector, Minimal, Track, Drag (0–100), Rally (G-метр), Retro 80s, Cruise, Dyno, Ribbon. Тема может следовать за кнопками SPORT / COMFORT / ECO PRO. | ID7 | проверено на машине | MIT |
| [Cluster Themes (Perea)](https://github.com/alexpereap/pereaperformance-idrive7-apps) | Темы приборки bimmer-lab с исправлением установки: та же GT3/M/Sport и остальные, плюс правка HmiMediaState на HMI_CID. | ID7 | не проверено | MIT |
| [Custom Cluster](https://github.com/NamelsMissing/mgu-apps) | Своя приборка из набора NamelsMissing: собственные раскладки и виджеты. | ID7 | не проверено | GPL-3.0 |
| [ETA Bar](https://github.com/arefahmad/idrive7-apps) | Время прибытия, остаток времени и дистанция из Apple Maps на нижней полосе приборки во время маршрута в CarPlay. | ID7 | не проверено | MIT |
| [Gear Cluster](https://github.com/sergshamiryan/mgu-gear-cluster) | Показывает передачу D1–D8 на приборке. | ID7 | не проверено | не указана |
| [HUD Widgets](https://github.com/bimmer-lab/apps) | Свои показания на лобовом стекле: передача, лампы переключения, наддув, температуры масла, ОЖ и впуска, G-метр и поездка — десять раскладок в Classic, M и Night. | ID7 | проверено на машине | MIT |
| [M Track Cluster](https://github.com/pinguinooo/idrive7-apps) | Крышка приборки в стиле M Track на Sport+: тахометр с брекетами, передача, боковые панели, лампы переключения. | ID7 | не проверено | MIT |
| [Maps on cluster](https://github.com/robertnisipeanu/idrive-apps) | Показывает карту CarPlay или Android Auto на приборной панели, по желанию — и на HUD. На поддерживаемых машинах включается сам после установки и перезагрузки головы. | ID7 | проверено на машине | GPL-3.0 |
| [MX Classic Cluster](https://github.com/cruzen991/Cluster) | Классические круглые шкалы поверх штатных: спидометр, тахометр с наддувом и температурой масла, окно передачи, три стиля и лампы переключения. | ID7 | не проверено | не указана |
| [Redline](https://github.com/cauliflowermossgrape/idrive7-apps) | Полноэкранный тахометр с лампами переключения, передачей, оценкой переключений и защитой от раскрутки на холодном моторе; HUD от @biscotit. | ID7/ID8 | проверено на машине | MIT |
| [Shift Lights](https://github.com/evangoyuk/mgu-store-apps) | Лампы переключения на приборке и HUD с настраиваемым порогом. | ID7 | не проверено | MIT |
| [Shift Lights (adam)](https://github.com/pinguinooo/idrive7-apps) | Лампы переключения на приборке и HUD с порогами по режимам движения и защитой холодного мотора. | ID7 | не проверено | MIT |
| [Speed Limit](https://github.com/hexlay/idrive7-custom-apps) | Знак ограничения скорости на лобовом стекле и на приборке — по офлайн-карте OpenStreetMap, без интернета и без карт BMW. | ID7 | только стенд/эмулятор | GPL-3.0 |
| [Turn View](https://github.com/IterioDev/car-apps) | Камера переднего вида в приборке, плюс карточка поворота и синие шевроны у поворота — из BMW-навигации, CarPlay или Android Auto. Камера показывается и без маршрута. | ID7/ID8 | проверено на машине | PolyForm Strict |
| [Waze Cards](https://github.com/noth4m4d/mgu-hamadstools) | Waze Cards | ID7 | не проверено | GPL-3.0 |
| [Waze Cards service](https://github.com/noth4m4d/mgu-hamadstools) | Waze Cards service | ID7 | не проверено | GPL-3.0 |
| [Waze HUD](https://github.com/JustAnotherPU/waze-hud) | Стрелки Waze и карта на HUD и приборке от JustAnotherPU. | ID7 | не проверено | GPL-3.0 |
| [Waze HUD on cluster](https://github.com/JustAnotherPU/waze-hud) | Waze HUD on cluster | ID7 | не проверено | GPL-3.0 |
| [Waze on cluster (служба)](https://github.com/kern4466/mgu-store-ua) | Фоновый демон, который держит карту CarPlay/AA на приборке: его запускает приложение Maps on cluster. | ID7 | не проверено | GPL-3.0 |
| [Только важное](https://github.com/istt1899/x3) | Минималистичный HUD: на лобовом остаётся только то, что нужно в дороге. | ID7 | не проверено | не указана |

## Диагностика и сервис

| Приложение | Что делает | HMI | Статус | Лицензия |
|---|---|---|---|---|
| [Aurelm Engine Care](https://github.com/aurelmarius/bmw-apps) | Aurelm Engine Care | ID7 | не проверено | не указана |
| [Battery & Electrical](https://github.com/DimonPrograms/dimonprograms-apps) | Электрика: напряжение 12 В, ток, заряд и здоровье АКБ — только чтение. | ID7 | не проверено | MIT |
| [Car Care](https://github.com/arefahmad/idrive7-apps) | Свои интервалы ТО по одометру машины: масло каждые 5 000 км, свечи, катушки, жидкости, фильтры — отдельно от штатного CBS. | ID7 | только стенд/эмулятор | MIT |
| [Dimon Dtc Scanner](https://github.com/DimonPrograms/dimonprograms-apps) | Dimon Dtc Scanner | ID7 | не проверено | MIT |
| [Dimon Warmup](https://github.com/DimonPrograms/dimonprograms-apps) | Dimon Warmup | ID7 | не проверено | MIT |
| [DPF Monitor](https://github.com/NamelsMissing/mgu-apps) | Сажевый фильтр дизеля: загрузка сажи, регенерации, интервалы и история, плюс живые данные по регенерации. | ID7 | не проверено | GPL-3.0 |
| [F44 Traffic Diag](https://github.com/benspa900/mon-vitals-idrive7) | F44 Traffic Diag | ID7 | не проверено | MIT |
| [Fault Scanner](https://github.com/cauliflowermossgrape/idrive7-apps) | Читает и стирает память ошибок во всех блоках управления машины, показывает активные сообщения Check Control. | ID7/ID8 | проверено на машине | MIT |
| [Fault Watch](https://github.com/arefahmad/idrive7-apps) | Фоновые сканирования памяти ошибок и таймлайн изменений: какая ошибка появилась, на какой скорости, передаче, оборотах и температуре. | ID7 | не проверено | MIT |
| [MGU Audio Diagnostics (read-only)](https://github.com/NamelsMissing/mgu-apps) | MGU Audio Diagnostics (read-only) | ID7 | не проверено | GPL-3.0 |
| [Misfire Watch](https://github.com/arefahmad/idrive7-apps) | Фоном пишет пропуски зажигания по каждому цилиндру за каждую поездку: обороты, скорость, передача и нагрузка в момент пропуска. | ID7 | не проверено | MIT |
| [Moonride streaming service](https://github.com/JustAnotherPU/moonride) | Moonride streaming service | ID7 | не проверено | GPL-3.0 |
| [RideWatch service](https://github.com/JustAnotherPU/ridewatch) | RideWatch service | ID7 | не проверено | GPL-3.0 |
| [Service](https://github.com/cauliflowermossgrape/idrive7-apps) | Сервисные интервалы из приборки: масло, тормоза, тормозная жидкость, vehicle check, инспекции — остаток по километрам и дате; сброс тормозной жидкости и vehicle check. | ID7 | не проверено | MIT |
| [Tire Setup](https://github.com/arefahmad/idrive7-apps) | Монитор давления в шинах человеческим языком: почему не проходит автодетект, список колёс, последний сброс, плюс действия шинного меню iDrive. | ID7 | не проверено | MIT |
| [Warm-Up](https://github.com/cauliflowermossgrape/idrive7-apps) | Калькулятор прогрева: время до «готов», безопасный лимит оборотов, турбо-кулдаун и счётчик холодных пусков. | ID7 | не проверено | MIT |
| [Здоровье X3](https://github.com/istt1899/x3) | Сводка состояния машины из набора istt1899: ошибки, сервис, ключевые параметры. | ID7 | не проверено | не указана |
| [Тёплый старт](https://github.com/istt1899/x3) | Подготовка машины к поездке: прогрев и климат по расписанию. | ID7 | не проверено | не указана |

## Замеры и телеметрия

| Приложение | Что делает | HMI | Статус | Лицензия |
|---|---|---|---|---|
| [Aurelm Lap Record](https://github.com/aurelmarius/bmw-games) | Aurelm Lap Record | ID7 | не проверено | не указана |
| [Aurelm Track Defender](https://github.com/aurelmarius/bmw-games) | Aurelm Track Defender | ID7 | не проверено | не указана |
| [Brake Test](https://github.com/cauliflowermossgrape/idrive7-apps) | Тормозной путь 100–0 и 200–0, пиковое замедление и отслеживание фейдинга тормозов. | ID7 | проверено на машине | MIT |
| [Dimon Brake Test](https://github.com/DimonPrograms/dimonprograms-apps) | Dimon Brake Test | ID7 | не проверено | MIT |
| [Dimon Car Vitals](https://github.com/DimonPrograms/dimonprograms-apps) | Dimon Car Vitals | ID7 | не проверено | MIT |
| [Dimon Draggy](https://github.com/DimonPrograms/dimonprograms-apps) | Dimon Draggy | ID7 | не проверено | MIT |
| [Dimon Dyno](https://github.com/DimonPrograms/dimonprograms-apps) | Dimon Dyno | ID7 | не проверено | MIT |
| [Dimon Gforce](https://github.com/DimonPrograms/dimonprograms-apps) | Dimon Gforce | ID7 | не проверено | MIT |
| [Dimon Live Data](https://github.com/DimonPrograms/dimonprograms-apps) | Dimon Live Data | ID7 | не проверено | MIT |
| [Dimon Redline](https://github.com/DimonPrograms/dimonprograms-apps) | Dimon Redline | ID7 | не проверено | MIT |
| [Drag Timer](https://github.com/cauliflowermossgrape/idrive7-apps) | Таймер 0–100, 100–200 и 1/4 мили с сохранением лучших результатов. | ID7 | проверено на машине | MIT |
| [Drive Log](https://github.com/arefahmad/idrive7-apps) | Каждая поездка в фоне: дистанция, максимальная скорость, 0–60, пиковые g и температуры; калибруется по Dragy и потом считает 0–60 «как Dragy» без него. | ID7 | не проверено | MIT |
| [Engine Config](https://github.com/cauliflowermossgrape/idrive7-apps) | Закрылок выпуска OEM / OPEN / CLOSE через штатную диагностику или по режиму движения; с BM3 или MHD — переключение карт, burbles, ASD и Max Cooling; экспериментально — отключение xDrive. | ID7 | проверено на машине | MIT |
| [Exhaust Flap](https://github.com/evangoyuk/mgu-store-apps) | Закрылок выпуска: открыть, закрыть, вернуть штатный режим. | ID7 | не проверено | MIT |
| [G-Force](https://github.com/cauliflowermossgrape/idrive7-apps) | Круг трения с огибающей сцепления, пиковые g по направлениям и рекорды сессии. | ID7 | проверено на машине | MIT |
| [Track Mode](https://github.com/DimonPrograms/dimonprograms-apps) | Лаптаймер: сектора, лучший круг и дельта к нему в реальном времени. | ID7 | не проверено | MIT |
| [Virtual Dyno](https://github.com/cauliflowermossgrape/idrive7-apps) | Кривая мощности и момента по одному полному разгону, с сохранением и сравнением с прошлыми. | ID7 | проверено на машине | MIT |

## Данные с машины

| Приложение | Что делает | HMI | Статус | Лицензия |
|---|---|---|---|---|
| [Benspa Vitals](https://github.com/benspa900/mon-vitals-idrive7) | Личная приборка на базе M Vitals: те же группы двигателя и температур, но со своими экранами и демо-данными. | ID7 | не проверено | MIT |
| [Eco Coach](https://github.com/NamelsMissing/mgu-apps) | Тренажёр экономии: расход, советы по педали и оценка поездки. | ID7 | не проверено | GPL-3.0 |
| [eDrive](https://github.com/cauliflowermossgrape/idrive7-apps) | Реальный электро-запас хода, мощность батареи, ячейки, климат, SOH и энергия ВВ-батареи, журнал зарядок, 12 В батарея и виджет; на 48 В мягком гибриде — его батарея и DC/DC. | ID7 | не проверено | MIT |
| [eDrive Live](https://github.com/eroobeeroo/idrive7-apps) | Делится зарядом, мощностью и температурой ВВ-батареи с кластерными приложениями: из него Cluster Layouts и Cluster Centre берут данные гибрида. | ID7 | не проверено | PolyForm NC |
| [Engine Vitals](https://github.com/pinguinooo/idrive7-apps) | Наддув, мощность, момент, передача и температуры с «перехватом» экрана до прогрева и вкладкой турбо-кулдауна. | ID7 | не проверено | MIT |
| [Flex Fuel](https://github.com/alexpereap/pereaperformance-idrive7-apps) | Этанол в баке на MHD-прошитом DME: две шкалы — сколько этанола использует прошивка и что показывает датчик, плюс калькулятор смешивания под целевую долю. | ID7 | не проверено | MIT |
| [Live Data](https://github.com/cauliflowermossgrape/idrive7-apps) | Read-only поток значений с машины и блоков, бортовой компьютер с расходом и стоимостью топлива, свои экраны приборов — один можно вывести виджетом. | ID7 | не проверено | MIT |
| [M Vitals](https://github.com/cauliflowermossgrape/idrive7-apps) | Приборка на экране: двигатель, температуры, впуск, топливо, зажигание, шины и шасси — готовыми группами. | ID7 | не проверено | MIT |
| [M-Copilot](https://github.com/hexlay/idrive7-custom-apps) | ИИ-штурман: отвечает на вопросы данными самой машины — живые значения, сообщения, сервисный лист, память ошибок с расшифровками BMW, быстрый опрос ЭБУ. | ID7 | не проверено | GPL-3.0 |
| [Transmission Config](https://github.com/cauliflowermossgrape/idrive7-apps) | Экспериментальный монитор ZF 8HP: живые данные, адаптации заполнения пакетов, карты переключений и история температур. | ID7 | не проверено | MIT |
| [Поездки и расходы](https://github.com/istt1899/x3) | Журнал поездок с расходом и стоимостью топлива. | ID7 | не проверено | не указана |

## Музыка, видео, игры

| Приложение | Что делает | HMI | Статус | Лицензия |
|---|---|---|---|---|
| [Aurelm Blackjack](https://github.com/aurelmarius/bmw-games) | Aurelm Blackjack | ID7 | не проверено | не указана |
| [Aurelm Pinball](https://github.com/aurelmarius/bmw-games) | Aurelm Pinball | ID7 | не проверено | не указана |
| [Aurelm Snake](https://github.com/aurelmarius/bmw-games) | Aurelm Snake | ID7 | не проверено | не указана |
| [Aurelm Solitaire](https://github.com/aurelmarius/bmw-games) | Aurelm Solitaire | ID7 | не проверено | не указана |
| [Car Lyrics](https://github.com/arefahmad/idrive7-apps) | Полноэкранный синхронный текст песен для Apple Music через CarPlay, Bluetooth или USB, с обложкой альбома. | ID7 | не проверено | MIT |
| [Dimon Doom](https://github.com/DimonPrograms/dimonprograms-apps) | Dimon Doom | ID7 | не проверено | MIT |
| [Doodle Jump](https://github.com/kxrxh/doodle-jump-mgu) | Doodle Jump на экране головы. | ID7 | не проверено | MIT |
| [Doom](https://github.com/cauliflowermossgrape/idrive7-apps) | Doom (Freedoom: Phase 1) на экране iDrive: меню со всеми настройками, игра на весь экран, управление контроллером, BACK — выход в меню с сохранением. | ID7/ID8 | проверено на машине | MIT |
| [GameStation PCM Output](https://github.com/NamelsMissing/mgu-apps) | GameStation PCM Output | ID7 | не проверено | GPL-3.0 |
| [GameStation Retro Cores](https://github.com/NamelsMissing/mgu-apps) | GameStation Retro Cores | ID7 | не проверено | GPL-3.0 |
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
| [YouTube Checks](https://github.com/Drake1804/bube-releases) | YouTube Checks | ID7 | не проверено | GPL-3.0 |
| [YouTube Checks helper](https://github.com/Drake1804/bube-releases) | YouTube Checks helper | ID7 | не проверено | GPL-3.0 |
| [YouTube player](https://github.com/Drake1804/bube-releases) | YouTube player | ID7 | не проверено | GPL-3.0 |
| [YouTube player](https://github.com/Drake1804/bube-releases) | Личный YouTube-плеер для головы: поиск и воспроизведение через свой сервис. | ID7 | не проверено | GPL-3.0 |
| [Нарды](https://github.com/mistergahan/mgu-backgammon) | Длинные и короткие нарды: два игрока или против компьютера. | ID7 | не проверено | GPL-3.0 |
| [Тетрис](https://github.com/mistergahan/mgu-backgammon) | Тетрис под штурвал iDrive. | ID7 | не проверено | GPL-3.0 |

## Комфорт и салон

| Приложение | Что делает | HMI | Статус | Лицензия |
|---|---|---|---|---|
| [Ambient (aref)](https://github.com/arefahmad/idrive7-apps) | Подсветка салона из набора arefahmad: цвет и режимы. | ID7 | не проверено | MIT |
| [Ambient config](https://github.com/cauliflowermossgrape/idrive7-apps) | Любой цвет подсветки салона, анимации и отдельный «вид» под каждый режим движения. | ID7 | не проверено | MIT |
| [Aurelm Wheel Heat](https://github.com/aurelmarius/bmw-apps) | Aurelm Wheel Heat | ID7 | не проверено | не указана |
| [G21 Ambient](https://github.com/NamelsMissing/mgu-apps) | Подсветка салона для G21: цвет и режимы, привязанные к кузову. | ID7 | не проверено | GPL-3.0 |
| [G21 Heating Comfort](https://github.com/NamelsMissing/mgu-apps) | Обогрев руля и сидений с экрана для G21. | ID7 | не проверено | GPL-3.0 |
| [Gentleman](https://github.com/evangoyuk/mgu-store-apps) | Джентльмен-функция: пассажирское сиденье отъезжает назад и возвращается по команде. | ID7 | не проверено | MIT |
| [Light Flasher](https://github.com/NamelsMissing/mgu-apps) | Light Flasher | ID7 | не проверено | GPL-3.0 |
| [Seats](https://github.com/IterioDev/car-apps) | Движение сидений водителя и пассажира с центрального экрана, в том числе на ходу: каждое сиденье сбоку со своими кнопками, по три памяти на сиденье, «джентльмен-функция» и easy exit по открытию двери. | ID7/ID8 | проверено на машине | PolyForm Strict |
| [Start Climate](https://github.com/arefahmad/idrive7-apps) | Прогрев и климат с экрана: запуск подготовки салона перед поездкой. | ID7 | не проверено | MIT |
| [Студия света](https://github.com/istt1899/x3) | Редактор подсветки: сцены и цвета по зонам. | ID7 | не проверено | не указана |

## Система и сеть

| Приложение | Что делает | HMI | Статус | Лицензия |
|---|---|---|---|---|
| [Active Sound](https://github.com/NamelsMissing/mgu-apps) | Active Sound | ID7 | не проверено | GPL-3.0 |
| [Active Sound PCM Output](https://github.com/NamelsMissing/mgu-apps) | Active Sound PCM Output | ID7 | не проверено | GPL-3.0 |
| [Active Sound Phone Port](https://github.com/NamelsMissing/mgu-apps) | Active Sound Phone Port | ID7 | не проверено | GPL-3.0 |
| [AirPlay](https://github.com/noth4m4d/mgu-hamadstools) | AirPlay | ID7 | не проверено | GPL-3.0 |
| [AirPlay receiver](https://github.com/noth4m4d/mgu-hamadstools) | AirPlay receiver | ID7 | не проверено | GPL-3.0 |
| [Aurelm Myairplay](https://github.com/aurelmarius/bmw-apps) | Aurelm Myairplay | ID7 | не проверено | не указана |
| [Aurelm Speed Camera Warning](https://github.com/DarkMuse1/idrive7-apps-ru) | Aurelm Speed Camera Warning | ID7 | не проверено | MIT |
| [Car Explorer](https://github.com/arefahmad/idrive7-apps) | Ищет службы головы за функцией — подсветка, маршрут, GPS, климат — и показывает, что каждая умеет. | ID7 | не проверено | MIT |
| [CarPlay Map Mirror](https://github.com/Impossible43/vlad-mgu-apps) | CarPlay Map Mirror | ID7 | не проверено | не указана |
| [Cluster renderer](https://github.com/robertnisipeanu/idrive-apps) | Общий рендерер приборки и HUD: через него рисуют карты, темы, камеры и виджеты. | ID7 | не проверено | GPL-3.0 |
| [Dimon Service](https://github.com/DimonPrograms/dimonprograms-apps) | Dimon Service | ID7 | не проверено | MIT |
| [Equalizer DSP](https://github.com/NamelsMissing/mgu-apps) | Эквалайзер: правка АЧХ звука головы через DSP. | ID7 | не проверено | GPL-3.0 |
| [Equalizer PCM DSP](https://github.com/NamelsMissing/mgu-apps) | Equalizer PCM DSP | ID7 | не проверено | GPL-3.0 |
| [F44-Hud-Bridge](https://github.com/benspa900/mon-vitals-idrive7) | F44-Hud-Bridge | ID7 | не проверено | MIT |
| [GameStation Phone Port](https://github.com/NamelsMissing/mgu-apps) | GameStation Phone Port | ID7 | не проверено | GPL-3.0 |
| [GIF Home Network Bridge](https://github.com/NamelsMissing/mgu-apps) | GIF Home Network Bridge | ID7 | не проверено | GPL-3.0 |
| [iDrive Monitor](https://github.com/JustAnotherPU/mgu-apps) | Монитор самой головы: свободная память, история нагрузки, каждый процесс и приложение с потреблением RAM и CPU. | ID7 | проверено на машине | MIT |
| [Jap-Cams](https://github.com/JustAnotherPU/ridewatch) | Jap-Cams | ID7 | не проверено | GPL-3.0 |
| [Jap-Node22](https://github.com/pinguinooo/idrive7-apps) | Jap-Node22 | ID7 | не проверено | MIT |
| [Jap-Ridetube-D](https://github.com/pinguinooo/idrive7-apps) | Jap-Ridetube-D | ID7 | не проверено | MIT |
| [Jap-Tailscale](https://github.com/JustAnotherPU/mgu-apps) | Jap-Tailscale | ID7 | не проверено | MIT |
| [Light Show Phone Port](https://github.com/NamelsMissing/mgu-apps) | Light Show Phone Port | ID7 | не проверено | GPL-3.0 |
| [MGU Browser](https://github.com/pllanaio/mgu-browser) | Экспериментальный Chromium с навигацией штурвалом и вкладками. | ID7 | не проверено | MIT |
| [Phone Terminal](https://github.com/NamelsMissing/mgu-apps) | Терминал на голове: подключение к машине с телефона и вывод команд в реальном времени. | ID7 | не проверено | GPL-3.0 |
| [Phone Terminal Bridge](https://github.com/NamelsMissing/mgu-apps) | Phone Terminal Bridge | ID7 | не проверено | GPL-3.0 |
| [RideWatch](https://github.com/JustAnotherPU/ridewatch) | Камеры дома (UniFi Protect или любой RTSP) на центральном экране. | ID7 | не проверено | GPL-3.0 |
| [System Monitor](https://github.com/hexlay/idrive7-system-monitor) | Что занимает память и процессор головы: свободная RAM, история нагрузки и каждый процесс с потреблением. | ID7 | не проверено | GPL-3.0 |
| [Video Hub Network Bridge](https://github.com/NamelsMissing/mgu-apps) | Video Hub Network Bridge | ID7 | не проверено | GPL-3.0 |
| [Vlad-Carplay-Mirror](https://github.com/Impossible43/vlad-mgu-apps) | Vlad-Carplay-Mirror | ID7 | не проверено | не указана |
| [wireproxy](https://github.com/JustAnotherPU/mgu-apps) | wireproxy | ID7 | не проверено | MIT |
| [X3 Home bridge](https://github.com/istt1899/x3) | Служебный мост между головой и домашним сервером для X3 ↔ Дом. | ID7 | не проверено | не указана |
| [Сервис камер Атлас](https://github.com/istt1899/x3) | Сервис камер Атлас | ID7 | не проверено | не указана |
| [Яндекс Стрелка](https://github.com/istt1899/x3) | Офлайн-предупреждения о камерах по Калужской области. | ID7 | не проверено | не указана |

## Прочее

| Приложение | Что делает | HMI | Статус | Лицензия |
|---|---|---|---|---|
| [Aref Apps](https://github.com/arefahmad/idrive7-apps) | Служебная оболочка набора arefahmad — общий экран для его приложений. | ID7 | не проверено | MIT |
| [Aref Carwatch](https://github.com/arefahmad/idrive7-apps) | Aref Carwatch | ID7 | не проверено | MIT |
| [Aurelm Apex Chase](https://github.com/aurelmarius/bmw-games) | Aurelm Apex Chase | ID7 | не проверено | не указана |
| [Aurelm Hybrid Cost](https://github.com/aurelmarius/bmw-apps) | Aurelm Hybrid Cost | ID7 | не проверено | не указана |
| [Aurelm Lucky Sevens](https://github.com/aurelmarius/bmw-games) | Aurelm Lucky Sevens | ID7 | не проверено | не указана |
| [Aurelm Pit Wall](https://github.com/aurelmarius/bmw-games) | Aurelm Pit Wall | ID7 | не проверено | не указана |
| [Aurelm Ridge Duel](https://github.com/aurelmarius/bmw-games) | Aurelm Ridge Duel | ID7 | не проверено | не указана |
| [Aurelm Street Siege](https://github.com/aurelmarius/bmw-games) | Aurelm Street Siege | ID7 | не проверено | не указана |
| [Aurelm Tvhplayer](https://github.com/aurelmarius/bmw-apps) | Aurelm Tvhplayer | ID7 | не проверено | не указана |
| [Bimmer Code](https://github.com/istt1899/x3) | Кодирование функций X3 из машины: список опций и их включение. | ID7 | не проверено | не указана |
| [Dimon Edrive](https://github.com/DimonPrograms/dimonprograms-apps) | Dimon Edrive | ID7 | не проверено | MIT |
| [Dimon Live Adjustments](https://github.com/DimonPrograms/dimonprograms-apps) | Dimon Live Adjustments | ID7 | не проверено | MIT |
| [Dimon Zf8Hp](https://github.com/DimonPrograms/dimonprograms-apps) | Dimon Zf8Hp | ID7 | не проверено | MIT |
| [GIF Home](https://github.com/NamelsMissing/mgu-apps) | GIF Home | ID7 | не проверено | GPL-3.0 |
| [Mgu Unified](https://github.com/DarkMuse1/idrive7-apps-ru) | Mgu Unified | ID7 | не проверено | MIT |
| [Oap-Driverecorder-Next](https://github.com/DarkMuse1/idrive7-apps-ru) | Oap-Driverecorder-Next | ID7 | не проверено | MIT |
| [RideWatch](https://github.com/JustAnotherPU/ridewatch) | RideWatch | ID7 | не проверено | GPL-3.0 |
| [Robertn Store](https://github.com/kern4466/mgu-store-ua) | Robertn Store | ID7 | не проверено | GPL-3.0 |
| [X3 ↔ Дом](https://github.com/istt1899/x3) | Связка машины с умным домом: события машины и команды дому. | ID7 | не проверено | не указана |

## Как это выглядит

### Ambient config

![Ambient config](screens/ambient_config/01.png)

Быстрее штатного меню: оттенок выбирается полосой, а не девятью готовыми цветами BMW.

### Aurelm Myairplay

![Aurelm Myairplay](screens/aurelm_myairplay/01.png)

Ещё 1: [screens/aurelm_myairplay](screens/aurelm_myairplay)

### Aurelm Tvhplayer

![Aurelm Tvhplayer](screens/aurelm_tvhplayer/01.png)

Ещё 2: [screens/aurelm_tvhplayer](screens/aurelm_tvhplayer)

### Aurelm Wheel Heat

![Aurelm Wheel Heat](screens/aurelm_wheel_heat/01.png)

Ещё 1: [screens/aurelm_wheel_heat](screens/aurelm_wheel_heat)

### Brake Test

![Brake Test](screens/brake_test/01.webp)

Показывает не «сколько», а «как»: по замерам подряд видно, как тормоза плывут от нагрева.

### Car Care

![Car Care](screens/aref_carcare/01.png)

Для тех, кто меняет масло сам, но хочет сохранить бесплатное обслуживание BMW по CBS.

Ещё 2: [screens/aref_carcare](screens/aref_carcare)

### Car Explorer

![Car Explorer](screens/aref_explorer/01.png)

Инструмент «а можно ли на моей машине X» без чтения чужого кода.

Ещё 1: [screens/aref_explorer](screens/aref_explorer)

### Car Lyrics

![Car Lyrics](screens/aref_carlyrics/01.png)

Работает без Spotify: текст тянется из LRCLIB, обложка — из iTunes Search.

Ещё 2: [screens/aref_carlyrics](screens/aref_carlyrics)

### Cluster Centre

![Cluster Centre](screens/cluster_centre/01.png)

Самый аккуратный вариант: шкалы и предупреждения BMW не трогаются, меняется только центр.

Ещё 2: [screens/cluster_centre](screens/cluster_centre)

### Cluster Layouts

![Cluster Layouts](screens/cluster_layouts/01.png)

Рисует сама приборка, поэтому выглядит нативно, а не как наклейка поверх шкал.

Ещё 2: [screens/cluster_layouts](screens/cluster_layouts)

### Cluster Metrics

![Cluster Metrics](screens/cluster_metrics/01.jpg)

Не заменяет приборку целиком, а вписывает данные в свободные места — можно держать штатный вид. Виджеты справа переключаются кнопкой BC на руле.

Ещё 1: [screens/cluster_metrics](screens/cluster_metrics)

### Cluster Themes

![Cluster Themes](screens/cluster_themes/01.png)

Умеет вставлять карту Waze внутрь темы (hosting, cluster-render ≥0.8.2) и работать одновременно с HUD-раскладкой (≥0.5.1).

Ещё 2: [screens/cluster_themes](screens/cluster_themes)

### Cluster Themes (Perea)

![Cluster Themes (Perea)](screens/perea_cluster_themes/01.png)

Ставится там, где оригинальная 0.19.0 падает с generateSomeipInterfaces.

Ещё 2: [screens/perea_cluster_themes](screens/perea_cluster_themes)

### Doom

![Doom](screens/doom/01.png)

Доказательство, что рендерер головы тянет 60 fps в полном разрешении — с него началась вся история с играми.

### Drag Timer

![Drag Timer](screens/draggy/01.webp)

Разгон меряется по штатному сигналу скорости — без Dragy и без телефона.

### Drive Log

![Drive Log](screens/aref_drivelog/01.png)

Единственное приложение, которое калибруется по внешнему прибору, а не придумывает поправку.

Ещё 2: [screens/aref_drivelog](screens/aref_drivelog)

### eDrive

![eDrive](screens/edrive/01.png)

Единственное место, где видно SOH тяговой батареи и что реально происходит с 12 В.

Ещё 2: [screens/edrive](screens/edrive)

### eDrive Live

![eDrive Live](screens/edrive2/01.png)

Ставится один раз и снимает вопрос «откуда кластеру брать батарею».

Ещё 1: [screens/edrive2](screens/edrive2)

### Engine Config

![Engine Config](screens/live_adjustments/01.png)

Одна страница вместо трёх приложений и телефона: закрылок, карты и охлаждение рядом.

Ещё 2: [screens/live_adjustments](screens/live_adjustments)

### Fault Scanner

![Fault Scanner](screens/dtc_scanner/01.png)

Первый сканер ошибок, который появился на голове: работает по штатной диагностике, без адаптеров и телефона.

### Fault Watch

![Fault Watch](screens/aref_faultwatch/01.png)

Даёт контекст появления ошибки — то, чего не показывает ни один штатный сканер.

Ещё 2: [screens/aref_faultwatch](screens/aref_faultwatch)

### Flex Fuel

![Flex Fuel](screens/perea_mhd_flex/01.png)

Показывает расхождение «прошивка думает одно, датчик другое» — типичная причина бедной смеси на E30.

### G-Force

![G-Force](screens/gforce/01.webp)

По огибающей видно, сколько сцепления осталось: смена шин или покрытия читается сразу.

### HUD Widgets

![HUD Widgets](screens/idrive_hud_widgets/01.png)

Работает вместе с темой приборки (cluster-render ≥ 0.5.1), а не вместо неё.

Ещё 2: [screens/idrive_hud_widgets](screens/idrive_hud_widgets)

### Live Data

![Live Data](screens/live_data/01.png)

Конструктор: из любого сигнала собирается свой экран и вешается на домашний экран.

Ещё 2: [screens/live_data](screens/live_data)

### M Arcade

![M Arcade](screens/iabadia_m_arcade/01.webp)

Сделано специально под штурвал, а не порт с тача.

Ещё 2: [screens/iabadia_m_arcade](screens/iabadia_m_arcade)

### M-Copilot

![M-Copilot](screens/m_copilot/01.png)

Не «чат про машину», а чат с машиной: ответ строится на её текущих данных.

Ещё 2: [screens/m_copilot](screens/m_copilot)

### Maps on cluster

![Maps on cluster](screens/robertn_waze_cluster/01.jpg)

Единственный способ видеть карту в приборке без телефона на кронштейне: работает и с CarPlay, и с Android Auto.

Ещё 2: [screens/robertn_waze_cluster](screens/robertn_waze_cluster)

### Misfire Watch

![Misfire Watch](screens/aref_misfire/01.png)

Плавающую катушку или свечу ловит по накопленной статистике, а не по моменту, когда чек уже загорелся.

Ещё 2: [screens/aref_misfire](screens/aref_misfire)

### Parked Games

![Parked Games](screens/parked_games/01.png)

Единственный набор, где управление только штурвалом iDrive и жёсткая блокировка «только на стоянке» (≤15 км/ч) — играет не сломать.

Ещё 2: [screens/parked_games](screens/parked_games)

### Redline

![Redline](screens/redline/02.png)

Из него же растут лампы переключения в чужих темах (Cluster Themes, M Track): Redline задаёт shift point и оценку переключения.

Ещё 1: [screens/redline](screens/redline)

### Seats

![Seats](screens/iteriodev_seats/01.png)

Сиденья, которые в штатном меню спрятаны на три уровня вглубь, вынесены на одну страницу с наглядной схемой.

Ещё 2: [screens/iteriodev_seats](screens/iteriodev_seats)

### Service

![Service](screens/service/01.png)

Всё, что обычно спрятано в меню приборки, собрано одним списком.

### Shift Lights (adam)

![Shift Lights (adam)](screens/adam_shiftlights/01.png)

Свои пороги на каждый режим, ночное затемнение по датчику света.

Ещё 2: [screens/adam_shiftlights](screens/adam_shiftlights)

### Speed Limit

![Speed Limit](screens/speed_limit/01.png)

Работает там, где нет данных BMW: только GPS и локальная карта региона.

Ещё 2: [screens/speed_limit](screens/speed_limit)

### Spotify

![Spotify](screens/spotify/01.png)

Единственный способ управлять Spotify с головы без CarPlay — работает поверх любого источника звука.

Ещё 2: [screens/spotify](screens/spotify)

### System Monitor

![System Monitor](screens/sys_monitor/01.png)

По нему видно, какое приложение течёт по памяти и почему HMI начинает тормозить.

Ещё 2: [screens/sys_monitor](screens/sys_monitor)

### Transmission Config

![Transmission Config](screens/zf8hp/01.png)

Единственный способ увидеть адаптации коробки без дилерского оборудования.

Ещё 1: [screens/zf8hp](screens/zf8hp)

### Turn View

![Turn View](screens/iteriodev_turnview/01.png)

Заполняет приборку тем, что раньше было только в штатной навигации: кадр камеры + подсказка поворота в одном месте.

Ещё 2: [screens/iteriodev_turnview](screens/iteriodev_turnview)

### Virtual Dyno

![Virtual Dyno](screens/dyno/01.png)

Виртуальный стенд: на одном и том же участке прирост от прошивки видно глазом.

### Warm-Up

![Warm-Up](screens/warmup/01.webp)

Считает по температуре масла, а не по антифризу: видно, когда мотор реально готов к нагрузке.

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
- **Ambient (aref)** — `arefahmad/idrive7-apps` (repo-tree, MIT)
- **Aref Apps** — `arefahmad/idrive7-apps` (repo-tree, MIT)
- **Car Care** — `arefahmad/idrive7-apps` (repo-tree, MIT)
- **Car Lyrics** — `arefahmad/idrive7-apps` (repo-tree, MIT)
- **Aref Carwatch** — `arefahmad/idrive7-apps` (repo-tree, MIT)
- **Drive Log** — `arefahmad/idrive7-apps` (repo-tree, MIT)
- **ETA Bar** — `arefahmad/idrive7-apps` (repo-tree, MIT)
- **Car Explorer** — `arefahmad/idrive7-apps` (repo-tree, MIT)
- **Fault Watch** — `arefahmad/idrive7-apps` (repo-tree, MIT)
- **Aref HUD** — `arefahmad/idrive7-apps` (repo-tree, MIT)
- **Misfire Watch** — `arefahmad/idrive7-apps` (repo-tree, MIT)
- **Start Climate** — `arefahmad/idrive7-apps` (repo-tree, MIT)
- **Tire Setup** — `arefahmad/idrive7-apps` (repo-tree, MIT)
- **M Track Cluster** — `pinguinooo/idrive7-apps` (repo-tree, MIT)
- **Shift Lights (adam)** — `pinguinooo/idrive7-apps` (repo-tree, MIT)
- **Engine Vitals** — `pinguinooo/idrive7-apps` (repo-tree, MIT)
- **Jap-Node22** — `pinguinooo/idrive7-apps` (repo-tree, MIT)
- **Jap-Ridetube-D** — `pinguinooo/idrive7-apps` (repo-tree, MIT)
- **RideTube** — `pinguinooo/idrive7-apps` (repo-tree, MIT)
- **Aurelm Engine Care** — `aurelmarius/bmw-apps` (repo-tree, не указана)
- **Aurelm Hybrid Cost** — `aurelmarius/bmw-apps` (repo-tree, не указана)
- **Aurelm Myairplay** — `aurelmarius/bmw-apps` (repo-tree, не указана)
- **Aurelm Tvhplayer** — `aurelmarius/bmw-apps` (repo-tree, не указана)
- **Aurelm Wheel Heat** — `aurelmarius/bmw-apps` (repo-tree, не указана)
- **Aurelm Apex Chase** — `aurelmarius/bmw-games` (repo-tree, не указана)
- **Aurelm Blackjack** — `aurelmarius/bmw-games` (repo-tree, не указана)
- **Aurelm Lap Record** — `aurelmarius/bmw-games` (repo-tree, не указана)
- **Aurelm Lucky Sevens** — `aurelmarius/bmw-games` (repo-tree, не указана)
- **Aurelm Pinball** — `aurelmarius/bmw-games` (repo-tree, не указана)
- **Aurelm Pit Wall** — `aurelmarius/bmw-games` (repo-tree, не указана)
- **Aurelm Ridge Duel** — `aurelmarius/bmw-games` (repo-tree, не указана)
- **Aurelm Snake** — `aurelmarius/bmw-games` (repo-tree, не указана)
- **Aurelm Solitaire** — `aurelmarius/bmw-games` (repo-tree, не указана)
- **Aurelm Street Siege** — `aurelmarius/bmw-games` (repo-tree, не указана)
- **Aurelm Track Defender** — `aurelmarius/bmw-games` (repo-tree, не указана)
- **Active Sound** — `NamelsMissing/mgu-apps` (repo-tree, GPL-3.0)
- **Cluster Lyrics** — `NamelsMissing/mgu-apps` (repo-tree, GPL-3.0)
- **Custom Cluster** — `NamelsMissing/mgu-apps` (repo-tree, GPL-3.0)
- **DPF Monitor** — `NamelsMissing/mgu-apps` (repo-tree, GPL-3.0)
- **Eco Coach** — `NamelsMissing/mgu-apps` (repo-tree, GPL-3.0)
- **Equalizer DSP** — `NamelsMissing/mgu-apps` (repo-tree, GPL-3.0)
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
- **Benspa Vitals** — `benspa900/mon-vitals-idrive7` (repo-tree, MIT)
- **F44-Hud-Bridge** — `benspa900/mon-vitals-idrive7` (repo-tree, MIT)
- **F44 Traffic Diag** — `benspa900/mon-vitals-idrive7` (repo-tree, MIT)
- **MX Classic Cluster** — `cruzen991/Cluster` (repo-tree, не указана)
- **Gear Cluster** — `sergshamiryan/mgu-gear-cluster` (repo-tree, не указана)
- **Doodle Jump** — `kxrxh/doodle-jump-mgu` (repo-tree, MIT)
- **M Arcade** — `iAbadia/idrive-games` (repo-tree, GPL-3.0)
- **Нарды** — `mistergahan/mgu-backgammon` (repo-tree, GPL-3.0)
- **Тетрис** — `mistergahan/mgu-backgammon` (repo-tree, GPL-3.0)
- **Cluster Metrics** — `chyiz/mgu-apps` (repo-tree, GPL-3.0)
- **MGU Browser** — `pllanaio/mgu-browser` (repo-tree, MIT)
- **Vlad-Carplay-Mirror** — `Impossible43/vlad-mgu-apps` (repo-tree, не указана)
- **CarPlay Map Mirror** — `Impossible43/vlad-mgu-apps` (repo-tree, не указана)
- **Battery & Electrical** — `DimonPrograms/dimonprograms-apps` (repo-tree, MIT)
- **Dimon Brake Test** — `DimonPrograms/dimonprograms-apps` (repo-tree, MIT)
- **Dimon Car Vitals** — `DimonPrograms/dimonprograms-apps` (repo-tree, MIT)
- **Dimon Doom** — `DimonPrograms/dimonprograms-apps` (repo-tree, MIT)
- **Dimon Draggy** — `DimonPrograms/dimonprograms-apps` (repo-tree, MIT)
- **Dimon Dtc Scanner** — `DimonPrograms/dimonprograms-apps` (repo-tree, MIT)
- **Dimon Dyno** — `DimonPrograms/dimonprograms-apps` (repo-tree, MIT)
- **Dimon Edrive** — `DimonPrograms/dimonprograms-apps` (repo-tree, MIT)
- **Dimon Gforce** — `DimonPrograms/dimonprograms-apps` (repo-tree, MIT)
- **Dimon Live Adjustments** — `DimonPrograms/dimonprograms-apps` (repo-tree, MIT)
- **Dimon Live Data** — `DimonPrograms/dimonprograms-apps` (repo-tree, MIT)
- **Dimon Redline** — `DimonPrograms/dimonprograms-apps` (repo-tree, MIT)
- **Dimon Service** — `DimonPrograms/dimonprograms-apps` (repo-tree, MIT)
- **Track Mode** — `DimonPrograms/dimonprograms-apps` (repo-tree, MIT)
- **Dimon Warmup** — `DimonPrograms/dimonprograms-apps` (repo-tree, MIT)
- **Dimon Zf8Hp** — `DimonPrograms/dimonprograms-apps` (repo-tree, MIT)
- **Parked Games** — `MaxxxFoka/IDRIVE7GAMES` (repo-tree, MIT)
- **Aurelm Speed Camera Warning** — `DarkMuse1/idrive7-apps-ru` (repo-tree, MIT)
- **Mgu Unified** — `DarkMuse1/idrive7-apps-ru` (repo-tree, MIT)
- **Oap-Driverecorder-Next** — `DarkMuse1/idrive7-apps-ru` (repo-tree, MIT)
- **Cluster Themes (Perea)** — `alexpereap/pereaperformance-idrive7-apps` (repo-tree, MIT)
- **Flex Fuel** — `alexpereap/pereaperformance-idrive7-apps` (repo-tree, MIT)
- **Robertn Store** — `kern4466/mgu-store-ua` (repo-tree, GPL-3.0)
- **Waze on cluster (служба)** — `kern4466/mgu-store-ua` (repo-tree, GPL-3.0)

## Правила базы

- В репозитории нет ни BMW SDK, ни собранных `javascript/app.js` — только карточки, описания и ссылки.
- Версия фиксируется коммитом и sha256; «последняя» версия без пина в каталог не попадает.
- Лицензия указывается всегда; PolyForm Noncommercial/Strict и «пакеты без исходников» не зеркалируются.
- Статус «проверено на машине» ставится только после запуска на реальной голове.
