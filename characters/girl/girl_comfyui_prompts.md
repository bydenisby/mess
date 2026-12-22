---
character_id: C02
document_type: reusable_comfyui_prompt_library
status: DRAFT
version: "0.1"
design_source: girl/girl.md
generation_plan: girl_generation_plan.md
---

# C02 — переиспользуемые промпты для ComfyUI Cloud

**DRAFT.** Блоки ниже — текстовые заготовки, не JSON графа и не команды запуска. Постоянные признаки взяты из [дизайна C02](girl/girl.md); рабочие значения не считаются утверждёнными. Полный список панелей, ракурсов и проверок — в [плане](girl_generation_plan.md).

## Сборка промпта

- **Positive:** `CHARACTER_ID + IDENTITY_C02 + VIEW + PALETTE_C02 + WARDROBE_C02 + STYLE_SHEET + PANEL + REFERENCE_ROLES`
- **Negative:** `NEG_BASE + NEG_STAGE` (для кистей и пары добавить соответствующие блоки ниже, не смешивая S03 с S04).

`CHARACTER_ID` — `Character C02.`; `VIEW` — вид, крупность и анатомическая сторона; `PANEL` — английский Main этапа и его строка из таблицы, без повторения вида, если он уже задан в `VIEW`. В `REFERENCE_ROLES` писать только про реально подключённые входы. Если C01 присутствует, добавить `C01_PAIR` и нужный `PAIR_S03` или `PAIR_S04`. Для кропов требования к скрытым областям — ограничения дизайна, а не команда поместить их в кадр.

В шаблоне с настоящим negative-входом помещать отрицательные блоки отдельно от positive. В шаблоне без него — использовать позитивные формулировки нужных признаков и короткий `KEEP_RULES` в основном тексте; не имитировать поддержку negative произвольным весом или синтаксисом. `IDENTITY_C02` копировать дословно; проверять, что текст влезает в актуальный лимит модели. Если нужно сократить, убрать необязательные stage-повторы, а не переписывать идентичность от панели к панели.

### `IDENTITY_C02` — постоянная модель

```text
C02 is a young adult woman, drawn as the same recognizable, non-photorealistic 2D anime character. Her face is a soft oval, broadest at the cheeks and tapering smoothly to a rounded chin. Her moderately sized eyes taper at both corners, with a stronger upper lid and softly arched brows with tapered outer ends. She has a soft rounded nose tip, a shallow upper-lip notch and a fuller lower lip defined by a midtone. Her forehead and brows are open. Dark chestnut, midline-parted hair has moderate crown volume, two main side masses and one rear mass; each side bends broadly below the cheekbone and turns outward at shoulder length. There is no fixed side asymmetry. She has gently sloping shoulders, a natural waist and adult body proportions. Her hands have five digits each, an independently readable thumb, a narrower wrist than palm and short natural nails.
```

### `PALETTE_C02` — рабочие локальные цвета

```text
Use these working local sRGB swatches in neutral light: skin base #C99F88, skin shadow #A7786A, dark chestnut hair #483330, hair shadow #352725, brows #4D3733, subdued brown iris #634C41, lower-lip midtone #A9746D, matte clay jacket #8B695D, gray-beige top #AAA096, charcoal trousers #393D3D. Keep face, neck and hands on the same skin base; lighting may alter appearance but does not change the materials.
```

HEX — ориентиры для ручной сверки, не обещание точного совпадения модели. Радужка и остальные точные свотчи — `WORKING`; из фото цвет не определять.

### `WARDROBE_C02` / `STYLE_SHEET`

```text
Keep the same matte, loose, straight-cut clay overshirt jacket with a turn-down collar, a plain gray-beige top and straight charcoal trousers. The jacket sleeves end at the wrists in a straight smooth edge, with the palms unobstructed. Keep the same costume across S02 through S04. Hands and wrists are bare of jewelry.
```

```text
Cinematic 2D anime character model study with realistic stylized proportions, fine colored contours, one main shadow tone, restrained soft skin transitions, and at most one small key-light catchlight per lit open eye. Use even neutral illumination, a plain neutral background and clean readable edges. Draw one panel without captions, lettering or decorative layout.
```

### `FOOTWEAR_C02` — обязательный блок ростовых панелей

```text
Footwear is mandatory: C02 wears a matching pair of women's ankle-height Chelsea boots, in matte deep espresso-brown leather (#403634), with gently rounded toes, tone-on-tone elastic side gussets, thin dark soles and low broad heels about 2 cm high. The charcoal trouser hems sit over the boot shafts without concealing the rounded toes or soles. Both entire boots are in frame and grounded on the same floor line. No bare toes, visible bare ankles, sneakers, thick platform soles, buckles, laces or logos.
```

[Vagabond Jillian](https://www.vagabond.com/gb/jillian-6243-001-20/) — визуальный ориентир силуэта челси, не точная товарная копия. Цвет, более низкий каблук и тонкая подошва — адаптация под C02. Ссылку использовать для ручной сверки; в генерацию передавать описание блока, не товарное фото.

### `REF_PHOTO02`, `REF_DRAWN_MASTER`, `REF_POSE` и `REF_PAIR`

Использовать по задаче; заменить `{slot}` реальным номером или именем входа, не менять изображения местами. `P01` обычно оставить только для ручной сверки. Если всё-таки нужен его локальный кроп, применять к одной области, закрыв остальные части кадра от кондиционирования, и добавить `Use this masked cue only for the direction of the gaze or the closed lip seam, as specified. Take no other design or styling cues from it.`

```text
Reference {slot} is the primary photograph for C02's observed face geometry and open forehead only. Use the written design for hair construction, colors and clothes. Keep the mouth gently closed and the neutral eyelids relaxed where the panel calls for neutrality. Do not copy the photo's expression, styling or photographic finish.
```

```text
Reference {slot} is the checked drawn master for C02's character design. Preserve its shape language, local colors and wardrobe. Change only the requested angle, expression, framing or pose. Treat any photo as a likeness check, not a style or costume source.
```

```text
Reference {slot} is a structural guide only. Use it for camera angle, joint placement, weight and stated anatomical sides, not for face, hair, anatomy proportions, clothing or color. Keep the image unflipped.
```

```text
Reference {slot_C02} is C02 only. Reference {slot_C01} is C01 only. Bind each face, silhouette and costume to its own character and preserve the requested screen positions. Do not blend their faces or exchange their cuffs.
```

### `NEG_BASE` / `KEEP_RULES`

```text
photorealism, visible 3D render, photo grain, scratches, color cast, thick black outline, bangs, concealed forehead, covered eyebrows, side part, short straight jaw-length bob, barrette, hair clip, permanent ear tuck, ring, bracelet, watch, jewelry, makeup copied from photo, hand posed against cheek copied from photo, clothing copied from photo, sharp V-shaped chin, oversized round eyes, many catchlights, permanent grin, heavy makeup, glossy lip outline, new facial marks, outfit change, printed logo, mirrored anatomy, distorted hands, extra digits, missing digits, ribbed cuff on C02, text, watermark
```

```text
Keep her forehead and both brows open, with centered shoulder-length waves, a rounded chin, restrained eyes and the original unadorned clay jacket. Leave her wrists and hair free of accessories. Keep anatomical left and right correct and do not flip the image.
```

### Модули нейтрали, масштаба и кисти

**`NEUTRAL_FACE`** — только для нейтрального лица; численные ориентиры проверять на фронтальном мастере, не пытаться измерять на ¾.

```text
In the neutral front view, cheek width is about 0.79 of the hairline-to-chin height. The inner-eye gap is about one eye width; the open eye is about 2.4 times as wide as it is high. Let the upper lid slightly overlap the iris without a strip of white above. Lips gently closed at rest, level corners, relaxed jaw.
```

**`BODY_SCALE`** — для ростового и парного масштаба.

```text
C02's working anatomical standing height is about 6.8 crown-to-chin head units, excluding footwear. The neutral scale references are 164 cm for C02 and 175 cm for C01 before shoe lift; preserve the required footwear in the image and account for sole and heel height at review. Do not interpret the standing height difference as a rule for seated crown heights.
```

**`HAND_R`** / **`NEG_HAND_R`** — для кадров с правой кистью.

```text
C02's anatomical right hand is visibly attached to her right forearm. A relaxed hand has five digits including the thumb; the wrist is narrower than the palm. The wrist-to-middle-fingertip length is approximately the face's hairline-to-chin height. Show the thumb-side joint and the straight smooth jacket edge at the wrist. Use short nails without colored polish.
```

```text
left hand substituted for C02's right hand, flipped thumb, fused fingers, extra or missing digits, floating hand, twisted wrist, long nails, nail polish, rings, bracelets, ribbed cuff on C02
```

### Модули для пары

**`C01_PAIR`** — не использовать в одиночных кадрах C02.

```text
C01 remains the separate young adult male model specified by his own checked reference. Keep his matte loose slate-blue sweatshirt without a hood, straight dark trousers and ribbed wrist cuff. Keep C02's separate face, open forehead, shoulder-length chestnut waves and smooth clay cuff.
```

**`PAIR_S03`** / **`NEG_S03`** — уличный ключ без касания.

```text
C01 is on screen-left with his anatomical left hand extended. C02 is on screen-right with her anatomical right hand extended. The hands have approached and begun to separate, with an unmistakable air gap between the fingers. Show C01's ribbed cuff and the straight smooth edge of C02's clay sleeve. Preserve C01's wrist position, angle, movement direction and scale for the cut.
```

```text
any hand contact, touching fingertips, clasped hands, overlap that hides the gap, C01 right hand, C02 left hand, swapped cuffs, flipped shot
```

**`PAIR_S04`** / **`NEG_S04`** — ключ момента контакта после склейки, не для S03 или `CP-05` до касания.

```text
Keep C01 on screen-left and C02 on screen-right. C02 initiates the contact with her anatomical right hand and gently takes C01's anatomical left palm, not his cuff. Match the position, angle, movement direction and scale of C01's wrist at the cut. Show a readable thumb orientation, natural finger overlap and small contact shadow. C02 is fully solid, with natural weight if the seat is in frame.
```

```text
reversed initiator, C01 right hand, C02 left hand, grabbing the sleeve or cuff, fused fingers, tight interlock, flipped shot, floating figure, transparent body, ghost glow
```

## Быстрые заготовки `VIEW + PANEL`

Добавлять к постоянным блокам выше. Эти **DRAFT**-заготовки можно использовать вместо пары `Main + строка таблицы`, если они описывают ту же панель.

| Задача | EN — переменный текст |
|---|---|
| Нейтральный анфас | `Head-and-shoulders neutral front view, 0 degrees. Level eye-height camera, full crown and hair ends in frame, centered axis and level mouth corners.` + `NEUTRAL_FACE` |
| Профиль, шаблон | `True 90-degree profile from her anatomical {left/right}; nose pointing screen-{left/right}. Show only the near eye and brow; preserve the face landmarks and shoulder-length hair.` |
| Выражение, шаблон | `Same crop, angle and lighting as the neutral master. Change only {gaze / eyelids / brow tension / closed-mouth corners}. Preserve facial geometry and keep the head stationary.` |
| Деталь, шаблон | `Single construction crop of {feature} from {parent view}, including {adjacent landmarks}. Preserve geometry, local colors and line weight; show no details hidden by hair or perspective.` |
| Правая кисть | `Technical crop from the forearm to the fingertips, relaxed open palm and visible wrist edge. Show her anatomical right hand without any horizontal flip.` + `HAND_R` |
| Поза в полный рост | `One whole-body {standing / walking / seated} key, with visible support and weight, feet and crown both in frame, fixed character proportions and outfit.` |
| Контакт и стык | `Technical close-up with both wrists, cuffs and fingertips visible, framed to compare the position of C01's wrist across the cut.` + ровно один из `PAIR_S03` / `PAIR_S04` |

Ни один блок не запускался.
