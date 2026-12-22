---
character_id: C02
document_type: character_sheet_generation_plan
status: DRAFT
version: "0.1"
platform: ComfyUI Cloud
generation_status: TA_01_HEAD_APPROVED_HEAD_PILOT_PENDING
prompt_library: girl_comfyui_prompts.md
---

# C02 (girl) — план графического Character Sheet

**DRAFT.** План и новые художественные предложения не утверждают дизайн. 35 основных панелей в пяти разделах; для turnaround предусмотрены отдельные ростовые дубли, для стыка рук — отдельный контрольный ключ S03. Это модельный лист, не раскадровка. Первый тест TA-01 не принят как эталон; подготовлен [workflow нового кандидата](workflows/README.md). История теста и статус нового запуска — в [манифесте](girl_cloud_production.json).

## Источники и приоритеты

| Код | Источник | Роль и ограничения |
|---|---|---|
| `M` | [C02 — `girl/girl.md`](girl/girl.md) | Фактический путь к указанной карточке. Главный источник дизайна: `AGREED` не менять, `WORKING` сохранять без дрейфа, `OBSERVED` не считать сведениями о скрытых ракурсах. Ранние каре, боковая прядь и заколка из `girl/description.md` не действуют. |
| `P02` | [face_reference_02.jpg](../references/characters/girl/face_reference_02.jpg) | Главный фотоисточник геометрии: овал, веки, брови, нос, губы; ориентир открытой укладки, подчинённый `M`. Не копировать приоткрытый рот, широко раскрытые глаза, одежду, макияж или фототон. Не выводить цвет радужки, кожи и волос из монохромного фото. |
| `P01` | [face_reference_01.jpg](../references/characters/girl/face_reference_01.jpg) | Только боковой взгляд и сомкнутые губы. По умолчанию — ручная сверка; в генератор только раздельно, локально ограничив область глаз или линии рта. Если роли нельзя изолировать, не подавать `P01`. Не переносить чёлку, руку у щеки, кольцо, браслет, укладку, одежду и повреждения снимка. |
| `F0` | [C02_front_v02.png](../references/characters/girl/C02_front_v02.png) | Существующий рисованный кандидат в анфас, не утверждённый эталон. Сначала сверить с `M` и `P02`; при расхождении не использовать как conditioning. |
| `STYLE` | [Visual Style Guide](../docs/visual/visual_style.md) | `PROPOSED`: кинематографическое 2D-аниме. Для листа — отделить считываемость модели от сценического света и живописной фактуры фона. |
| `SCENE` / `AUDIO` | [Сценарный план](../docs/poetry_scene_plan.md) / [аудиоплан](../docs/audio_plan.md#монтаж-s01s05) | Действие и порядок планов утверждены; актуальная черновая сетка — 880 кадров / 24 fps. Стык S03→S04 — граница кадра 510 (`00:21,250`), точку проверить на слух; приоритет совпадению руки. Не использовать устаревшие 801 кадр из визуального гайда. |
| `C01` | [Карточка C01](protagonist/protagonist.md), [анфас-кандидат](../references/characters/protagonist/C01_front_attempt_v03.png), [статус кандидата](../references/characters/protagonist/C01_views_comparison_v02.json) | Только для парных панелей. Анфас `USABLE_AS_FRONT_DRAFT`, не графический канон. Геометрию C02 им не кондиционировать. Профиль из файла сравнения не брать за анатомический эталон: сторона не установлена. |

**Утверждённые опоры:** `A` — [TA-01 v004, голова и плечи](../../references/characters/girl/character_sheet/C02_TA-01_head_front_v004_APPROVED.png); `B` — [TA-01 v002, ростовой анфас в челси](../../references/characters/girl/character_sheet/C02_TA-01_body_front_v002_APPROVED.png). Это допуск двух анфасных панелей, не всего листа. **Будущие опоры:** `V` — проверенные виды головы; `H-R` — проверенная правая кисть из `BG-05`, `H-L01` — проверенная левая кисть C01. После утверждения листа он основной визуальный эталон, а фото служат сверке сходства.

## Подготовка и маршрут Cloud

1. **Первый допуск — анфас.** Сверить `F0` с `M/P02`, при необходимости сделать отдельный нейтральный кандидат на основе `P02` и требований `M`. Проверить четыре якоря в порядке из карточки: открытый лоб и силуэт волос → овал щёк и округлый подбородок → верхнее веко и брови → более полная нижняя губа. В нейтральном анфасе ориентиры `WORKING`: `W/H ≈ 0,79`, промежуток между внутренними уголками ≈ ширине глаза, ширина раскрытого глаза ≈ 2,4 его высоты; над радужкой нет белой полосы. `H` — от середины линии роста до подбородка, `W` — ширина скул. Не переносить эти двумерные отношения на профиль.
2. **Лист строить из отдельных панелей.** Сначала `TA-01` и ключевые виды; после сверки можно параллелить независимые ракурсы, мимику и детали с общим эталоном. Затем `BG`, сольные `CP`, парные позы и ключи рук. Не получать противоположную сторону флипом и не использовать непринятый результат как источник для следующего. Для каждой серии повторять `IDENTITY_C02` дословно; управлять позой отдельно от внешности.
3. **Выбор шаблона — DRAFT, перед будущим запуском.** Для одного рисованного входа кандидат `flux_kontext_dev_basic`; для разделения C02/C01 — `api_nano_banana_pro` как кандидат для двух референсов; для позы/силуэта — проверить `image_qwen_Image_2512_controlnet` как отдельный структурный проход, не как гарантию идентичности. Проверить `get_template_schema` на число входов, тип контроля, размер, seed и наличие negative; занять все активные `LoadImage` своими опорами, исключить демо-входы. Автоматический turnaround не использовать как мастер: нужна явная анатомическая маркировка всех шести видов. Не использовать Full Photo ControlNet для `P01`; не давать фото геометрии управлять позой и одеждой.
4. **Разделять роли.** Рисованный эталон задаёт идентичность; подписанный эскиз/скелет или схема кистей (**DRAFT**, при необходимости) — только структуру. Отключить любые horizontal flips в подготовке, контроле и монтаже. Для парных панелей применять раздельные входы или области, если шаблон это поддерживает; если не удаётся разделить персонажей и геометрию, сначала утвердить одиночные опоры, затем сделать парную компоновку/локальную правку, а не смешивать портреты одним входом.
5. **Воспроизводимость.** Для будущих запусков фиксировать шаблон/версию модели, seed (если доступен), размер, позитивный/negative блоки, точные входы и параметры контроля; seed помогает сравнивать варианты, но не фиксирует идентичность сам по себе. Независимые задачи запускать пакетами только после допуска входов и отдельного разрешения; не включать зависимые правки в тот же пакет. Для платных шаблонов нужен отдельный допуск на расходы.

## Общие настройки панелей — DRAFT

- Мастер-панели: **PNG, sRGB**, ровный нейтральный фон, одинаковые поля в серии, мягкий нейтральный свет без цветных рефлексов. Тонкий цветной контур, один основной тон тени, мягкие переходы кожи, максимум один малый блик на каждом освещённом глазу. Свет сцены не меняет локальные свотчи. Размеры ниже — целевые; выбирать ближайший поддерживаемый нативный размер и не растягивать панели по осям. Подписи, направляющие и свотчи добавлять при сборке, не просить модель рисовать текст.
- `L/R` означают **видимую ближнюю анатомическую сторону C02**, не сторону листа: при взгляде со стороны её левого уха нос указывает влево по экрану, при взгляде с правой — вправо. Анфас: анатомическая правая C02 слева на изображении; со спины — справа. Маркировать сторону в задании и названии файла. Экранные стороны пары S03/S04 — отдельное поле, не замена анатомическим.
- Тело C02: около 6,8 высоты головы (макушка–подбородок), `164 см` против `175 см` C01 — рабочие параметры без обуви. В ростовом turnaround C02 обувь **обязательна**: добавлять `FOOTWEAR_C02` во все ростовые промпты. Оценку анатомического роста вести с поправкой на подошву и каблук, не считать обувь частью пропорции.
- Модульная сборка промптов: взять базу из [библиотеки](girl_comfyui_prompts.md), добавить английский **Main** выбранного этапа и одну строку EN из таблицы. `NEG_BASE` + **Negative** этапа идут в negative-вход, если он есть; иначе перенести критичные запреты в основной текст как инструкцию. Не подавать одновременно взаимоисключающие состояния (`no contact` S03 и контакт S04).

## 1. Character Turnaround — APPROVED

- **Цель:** шесть независимых нейтральных видов головы и ростовых дублей в том же порядке, чтобы проверить проекцию лица, волосы, рост и одежду. Ракурсы с непроверенной скрытой геометрией не выдавать за реконструкцию по фото.
- **Референсы:** `M`, `P02` для фронтальной сверки, `F0` только после QC; для остальных `A`, затем ближайший проверенный `V`; для ростовых дублей также `B` после его приёмки. `P01` не подавать.
- **Main (EN):** `Draw a single neutral model turnaround view of C02 at the specified anatomical angle. Keep her head upright, mouth gently closed where visible, shoulders relaxed, and camera projection consistent. Preserve the same skull, hair masses and wardrobe instead of redesigning hidden features.`
- **Negative (EN; добавить к `NEG_BASE`):** `head tilt, wide-angle distortion, swapped anatomical sides, mirrored profile, forced symmetry in projection, far eye or far eyebrow visible in a true profile, facial features visible from directly behind, cropped crown or feet in their respective registers`
- **Формат / композиция:** голова и плечи **1024×1024**, ростовые дубли **832×1216** или ближайший высокий формат. В головной серии камера на высоте глаз, весь объём волос и плечи в кадре; ростовой дубль — спокойная ортографическая или длиннофокусная подача, от макушки до подошв на общей линии пола, без наклона камеры и ракурсного сокращения. Для дубля добавить `FOOTWEAR_C02` и `Full-body companion at the same anatomical angle, relaxed neutral stance, crown and both complete boots in frame, same floor baseline.`
- **Проверка / идентичность:** наложить направляющие макушки, бровей, глаз, основания носа, линии губ и подбородка; в видах с перекрытием не дорисовывать скрытые точки. Сверить 6,8 головы в ростовом ряду, плечи, воротник, край рукава и линию волос до плеч. Не деформировать для совмещения; допустимы сдвиг и равномерный масштаб. Выступ носа, виски, скрытые уши и затылок — **DRAFT** до проверки.

| ID | Панель | EN — переменный блок | Контроль вида |
|---|---|---|---|
| TA-01 | Front View | `True front view, 0 degrees, centered facial axis and midline hair part, both brows unobstructed.` | Максимум ширины по скулам, мягкий подбородок, закрытый рот; сверить конструкторские ориентиры. |
| TA-02 | Left Profile | `True 90-degree profile from her anatomical left, nose pointing screen-left, left eye only.` | Дальнего глаза и брови нет; почти прямая спинка носа, округлый кончик, ухо не раскрывать искусственно. |
| TA-03 | Right Profile | `True 90-degree profile from her anatomical right, nose pointing screen-right, right eye only.` | Та же конструкция и высоты, самостоятельный кадр; нижняя губа не теряет объём. |
| TA-04 | Left 3/4 | `35–45 degrees from front, camera on her anatomical left, nose angled screen-left, nearer left cheek wider in projection.` | Дальний глаз и бровь короче, линия губ следует развороту, пробор поворачивается вместе с черепом. |
| TA-05 | Right 3/4 | `35–45 degrees from front, camera on her anatomical right, nose angled screen-right, nearer right cheek wider in projection.` | Сохранить разворот лицевой оси, обе массы волос без новой асимметрии; не зеркалить TA-04. |
| TA-06 | Back View | `Direct rear view, 180 degrees, shoulders level, show the shoulder-length rear hair mass and the back of the same jacket.` | Нет черт лица; боковые массы переходят в затылочную, длина и объём согласуются с профилями. Форма затылка **DRAFT**. |

## 2. Facial Expressions — DRAFT

- **Цель:** получить девять различимых состояний одной мимической модели. Новые степени выраженности — предложения **DRAFT**, не утверждённые эмоции сцен.
- **Референсы:** `M`, `A` / один проверенный `V`, `P02` для геометрии; `P01` — сверка только `Looking Away` и линии сомкнутых губ. Для всех девяти один выбранный базовый вид, предпочтительно анфас.
- **Main (EN):** `Draw one C02 expression study at the same head angle, crop and neutral light as the neutral master. Keep skull, eye shape, hairline and costume fixed. Change only gaze, eyelid opening, brow tension and small mouth-corner movements as specified.`
- **Negative (EN):** `new facial proportions, head tilt, open mouth, exposed teeth, broad grin, crying tears, theatrical grimace, extreme anime expression, blush symbols, displaced pupils, exaggerated makeup`
- **Формат / композиция:** **1024×1024**, от макушки до плеч; одинаковая ось головы, поля, высота глаз и масштаб. Для `Looking Away` сдвинуть взгляд, а не камеру/голову; поворот головы — `BG-03`. Лица не перекрашивать под настроение.
- **Проверка / идентичность:** наложить на `FE-01`, сравнить овал, пробор, места глаз, носа и губ; в закрытом глазе сохранить траекторию верхнего века. В немаркированном ряду выражения должны различаться, особенно Sad/Melancholic, Thoughtful/Looking Away и Slight Smile/Tender. Если лицо стало другим, исправлять область выражения, а не менять опору.

| ID | Панель | EN — переменный блок | Проверить |
|---|---|---|---|
| FE-01 | Neutral | `Level gaze, relaxed brows, gently closed lips, mouth corners level and at rest.` | Без улыбки и широко раскрытых глаз. |
| FE-02 | Slight Smile | `A very small lift at both closed-mouth corners, otherwise neutral eyes and brows.` | Улыбку задаёт рот, зубов нет. |
| FE-03 | Sad | `A slight lift of the inner brows, gaze lowered, mouth corners subtly lowered.` | Печаль различима без слёз или гримасы. |
| FE-04 | Melancholic | `A soft, distant, slightly lowered gaze, heavier upper lids, relaxed brows and closed lips.` | Меньше напряжения, чем в Sad; не сонливость. |
| FE-05 | Thoughtful | `Gaze held just off center and slightly downward, mild brow concentration, closed relaxed lips.` | Читается сосредоточенность без руки у лица. |
| FE-06 | Looking Away | `Shift both pupils toward the same off-camera side while the head remains still; keep lips closed and brows calm.` | Согласованная линия взгляда, направление записать в метаданных. |
| FE-07 | Tender | `Attentive gaze toward a nearby eye-level partner, softened lids and nearly neutral closed mouth.` | Теплота читается по векам и вниманию, не по широкой улыбке. |
| FE-08 | Concerned | `Bring the inner brows slightly together and raise them a touch, focus the gaze, keep a slight tension in the closed lips.` | Озабоченность, не гнев и не испуг. |
| FE-09 | Eyes Closed | `Both eyes softly closed along their natural upper-lid arcs, face at rest, no squeezing.` | Нет радужек и напряжённого зажмуривания. |

## 3. Hair & Face Details — DRAFT

- **Цель:** описать конструкцию волос и лица достаточно крупно, чтобы переиспользовать в последующих изображениях. Сначала брать нерастянутые кропы принятых видов; генерация/локальная правка — только если исходной детализации не хватает.
- **Референсы:** `M`, `A`, подходящие `V` (для затылка `TA-06` и профили), `P02` только для проверки видимой геометрии; `P01` только для линии смыкания губ. Нет подтверждённого фото висков и затылка.
- **Main (EN):** `Make a single construction detail study cropped from the checked viewing angle of C02. Preserve the parent image's geometry, line weight and local colors; show the specified feature and enough adjacent landmarks to compare it with the master.`
- **Negative (EN):** `isolated floating facial parts, strand-by-strand photorealism, decorative hairline, side part, bangs over eyebrows, invented ear shape or exposed ear, heavy eyeliner, glossy lipstick, new facial markings`
- **Формат / композиция:** **1024×1024**, для широкого парного кропа глаз или бровей ближайший ландшафтный формат около **1216×832**. Показывать соседние ориентиры вместо изолированных частей. Не менять масштаб раздельно для L/R, не тянуть кроп и не дорисовывать в нём скрытые элементы.
- **Проверка / идентичность:** сравнить кроп с родительским видом; боковые/затылочная массы стыкуются по высоте и длине. Не добавлять пряди на бровь, обязательного заправления за ухо или асимметрии. Спорная геометрия остаётся **DRAFT**, не становится каноном из одного крупного кропа.

| ID | Панель | EN — переменный блок | Что оставить в кадре / проверить |
|---|---|---|---|
| HD-01 | Front Hairline | `Show the open forehead, full front hairline, both temple transitions and brows below.` | Лоб и брови открыты; форма висков **DRAFT**. |
| HD-02 | Hair Parting | `Show the centered part and moderate crown volume, with both side masses starting from the same midline.` | Макушка и лоб; пробор не смещается. |
| HD-03 | Side Hair | `Use a labeled anatomical side view, with one broad bend below the cheekbone and outward ends at shoulder level.` | Висок, щека, шея и плечо; вторую сторону при необходимости дать отдельным кропом из другого `V`, не копией. |
| HD-04 | Back Hair | `Show the rear mass and how both side masses meet it, from crown down to shoulder level.` | Затылок, шея и плечи; не добавлять второй ярус, подстриженный затылок или новый декор. |
| HD-05 | Eyes | `Show both neutral eyes, stronger upper lids, tapered corners, upper lids slightly overlapping the irises.` | Захватить переносицу и брови; без белой полосы над радужкой в нейтрали. |
| HD-06 | Eyebrows | `Show both gently arched brows with tapered outer ends above the unobstructed upper lids.` | Лоб и верхние веки; мягкий подъём, без резкого излома. |
| HD-07 | Nose | `Show the soft rounded nose tip and short base shadow, without hard parallel bridge lines.` | Переносица, кончик и основание; точный выступ в проекции профиля — **DRAFT**. |
| HD-08 | Lips | `Show gently closed lips, a shallow upper-lip notch and a fuller lower lip defined by a soft midtone.` | Основание носа и подбородок; без помады и сплошной обводки нижней губы. |

## 4. Body & Gestures — DRAFT

- **Цель:** выделить механику стойки, шага, поворота, взгляда и правой кисти, отдельно от постановочных поз. Закрепить различие зазора и контакта на S03→S04.
- **Референсы:** `M`, `A/V`, `B`; подписанные позовые схемы при необходимости. Для правой кисти — проверенный немирроренный анатомический референс при наличии или **DRAFT**-схема по `M`, затем `H-R`. Для касания — `H-R`, `H-L01`, `C01`, `SCENE/AUDIO`. Нужный фотоэталон кисти пока не указан в материалах.
- **Main (EN):** `Draw one technical gesture study of C02, isolating the specified action. Preserve her body proportions and straight smooth wrist-level jacket cuff. When the right hand is featured, connect it visibly to C02's anatomical right forearm and keep the thumb orientation readable.`
- **Negative (EN):** `mirrored hands, wrong dominant side, reversed thumb, extra or missing fingers, fused fingers, disconnected wrist, broken joint, ribbed cuff on C02, touching the cuff instead of the palm, interlocking or gripping fingers tightly`
- **Формат / композиция:** стойка и шаг **832×1216**, поворот/взгляд **1024×1024**, кисти **1216×832**. Стойка/шаг — целый силуэт и линия пола; поворот — минимум голова, шея и плечи; кисти — от части предплечья до пальцев, обе манжеты при паре. Не обрезать ориентир, подтверждающий сторону.
- **Проверка / идентичность:** согласовать длину кисти (ориентир `H` лица), пять анатомических пальцев с учётом перекрытия, отделённый большой палец, запястье уже ладони, короткие ногти без контрастного лака. Кожа кистей и лица — одна локальная база; гладкий край C02 не путать с ребристым C01. Для динамики костюм и пропорции брать с `B`, а не подгонять к позовому контролю.

| ID | Панель | EN — переменный блок | Проверить |
|---|---|---|---|
| BG-01 | Neutral Standing | `Full-body neutral standing study, relaxed arms, both feet bearing weight, level shoulders and pelvis.` | Мера роста, скат плеч, колени и стопы без постоянного перекоса. |
| BG-02 | Walking | `Isolate a natural mid-stride walking key, with clear support foot, soft knee and small opposing arm swing.` | Опорная стопа и перенос веса читаются; без скольжения. |
| BG-03 | Turning Head | `Show the S02 turn toward C01: gaze leads, head follows, shoulders have only begun to turn.` | Отделены взгляд, угол головы и плеч; рот в покое. |
| BG-04 | Looking at Another Person | `Keep C02 on screen-right and direct her eyeline toward C01 off-frame on screen-left, without looking at the lens.` | Взгляд попадает в намеченную точку; корпус не разворачивается вместо взгляда. |
| BG-05 | Right Hand Open | `Show C02's anatomical right hand open and relaxed, palm readable, five digits total, straight smooth wrist cuff.` | Большой палец и лучевая сторона сверены с предплечьем. |
| BG-06 | Right Hand Reaching Forward | `Show C02 reaching forward with her anatomical right hand, with relaxed fingers and no contact with anything.` | Не выпрямлять локоть/пальцы до жёсткой линии; край рукава на месте. |
| BG-07 | Right Hand Touching Another Person's Hand | `S04: C02 on screen-right initiates gentle contact with her anatomical right palm on the anatomical left palm of C01 on screen-left. Show her smooth cuff and his ribbed cuff.` | Берёт ладонь, не манжет; естественные перекрытия и контактная тень без слияния пальцев. |

**Обязательный контрольный дубль `BG-06-S03` — не новая основная панель:** `S03: C02 on screen-right reaches with her anatomical right hand toward C01's anatomical left hand on screen-left. The hands begin to separate with a clear air gap between the fingers. Keep the wrist of C01 in the matched position and scale for S04.` Negative дополнительно: `touching hands, clasped hands, overlapping fingertips that hide the air gap`. С `BG-07` выровнять положение и вектор запястья C01, наклон и масштаб кистей, большие пальцы и края рукавов. Зазор S03 и инициированный C02 контакт S04 должны различаться без звука и в серой шкале. Не зеркалить. Точные метки стыка утверждаются в раскадровке/аниматике.

## 5. Character Poses — DRAFT

- **Цель:** показать цельные игровые позы с массой, опорой и дистанцией. `BG` исследует механику конкретного движения, а `CP` — законченный силуэт и отношения фигур. Нейтральный `BG-01` можно переиспользовать как опору для `CP-01`, сохраняя разные задачи панелей.
- **Референсы:** `M`, `A/V/B`, подходящие `FE/BG`; для пар — `C01` и `SCENE`; для `CP-05` плюс `BG-07/H-R/H-L01`. Для посадки взять схему опоры, а не новый дизайн локации. Утверждённую геометрию кровати, если появится, использовать при постановочной сверке, не заменять заглушкой в сценическом кадре.
- **Main (EN):** `Draw one readable whole-body pose study of C02, keeping the exact model, wardrobe and adult proportions. Show the weight-bearing foot or seat contact and a clear silhouette. In paired poses keep C01 and C02 separate in scale and identity and preserve the stated screen positions.`
- **Negative (EN):** `floating body, missing seat compression, broken weight transfer, crossed screen positions, merged silhouettes, costume swaps, new outfit, swapped cuff designs, bystanders, theatrical posing, ghost glow, translucent C02`
- **Формат / композиция:** сольные **832×1216**, парные около **1216×832** или шире при обоснованной необходимости. Одна линия пола/посадки; место для шага или вытянутой руки. **DRAFT:** для посадки допустим нейтральный блок в роли края матраса, без новой спальни; не заслонять колени, запястья и точки веса. В паре — разные силуэты и раздельные входы референсов.
- **Проверка / идентичность:** рост пары сверить отдельно в нейтральной стойке, не замерять по макушкам сидящих. Складки меняются от позы, не крой; лицо, волосы, локальные цвета и рукав от `A/V/B`. В S04 C02 справа, сидит на ранее пустом месте, матрас даёт опору/контактную тень, героиня материальна. В S01/S05 C02 отсутствует: эти позы туда не переносить.

| ID | Панель | EN — переменный блок | Проверить |
|---|---|---|---|
| CP-01 | Standing | `Solo complete standing pose; relaxed upright posture, subtle natural weight distribution and unchanged straight jacket silhouette.` | Читаемый силуэт без новой постоянной асимметрии. |
| CP-02 | Walking | `Solo whole-body walking pose based on the S02 stride, reserved movement and natural motion of hair ends, with space ahead.` | Весь шаг в кадре, волосы не меняют длину; естественный баланс. |
| CP-03 | Sitting | `Solo sitting study on a plain seat-edge proxy; show the supported pelvis, relaxed shoulders and stable foot placement.` | Вес приходится на опору, ткань складывается естественно. |
| CP-04 | Sitting Beside C01 | `S04 seated two-shot study: C01 screen-left, C02 on the previously empty seat at screen-right, both on the same bed edge, with natural weight and restrained proximity.` | Расстояние и общий край читаются; не переставлять пару. Это ключ посадки, не замена крупному плану контакта. |
| CP-05 | Reaching Towards C01 | `S04 seated reach from C02 on screen-right toward C01 on screen-left. She initiates the action with her anatomical right hand toward his anatomical left palm, with a slight natural forward shift and stable seated weight.` | Ключ подхода к контакту S04; следом используется `BG-07`. Не считывается как контакт в S03; рука движется от плеча, не отделяется от силуэта. |

## Приёмка и сборка — DRAFT

1. Отобрать панели по четырём якорям C02, свотчам из `M`, пропорциям, анатомической стороне, читаемости лица/действия. Для двоих — отдельно проверить масштаб, разные края рукавов и S03→S04. Любой дрейф уходит на локальную правку или повтор по принятому эталону, не на узаконивание новым кадром.
2. Сохранить отдельные исходные PNG и собрать пять страниц из принятых панелей детерминированно (например, Python/Pillow: только равномерный масштаб, сдвиг, поля и подписи; без отражения и геометрического варпа). Подписи использовать на чистовой сборке; в turnaround явно указать анатомическую сторону и угол. **DRAFT:** имена `C02_TA-02_head_L90_v001_DRAFT.png`, `C02_BG-06-S03_v001_DRAFT.png`; каталог будущих выходов — `references/characters/girl/character_sheet/`. Ничего утверждённого не перезаписывать.
3. К будущим файлам вести JSON-манифест: `panel_id`, `character_id`, `anatomical_side`, `screen_side`, `view_angle_deg`, `references`, `prompt_version`, `template`, `model`, `seed`, `dimensions`, `job_id`, `review_status`. Отмечать открытые вопросы (виски, профильный выступ носа, затылок, цвет глаз, обувь, графический эталон C01 и парные ключи). До явного утверждения лист и новые художественные решения остаются **DRAFT**.
