# Design

Reading this as: a personal portfolio for engineers, founders and hiring leads who have seen a hundred portfolios, staged as one night of Javanese shadow theatre (wayang kulit). Dial: ENERGY 3 / RHYTHM 3 / MOTION 3.

## The idea

In wayang kulit one person, the dalang, moves every puppet, speaks every voice and cues the orchestra, through the night until dawn. Ramdan works the same way: one developer directing a troupe of AI agents.

Four rules carry the whole site:

1. **Everything is shadow, except the work.** Letters, characters, ornaments and interface are shadows on a lamp-lit cloth. Real screens, the game and the Minecraft kingdom are the only things in full colour.
2. **Every project has two sides.** In front of the screen: what people see. Behind the screen: how it was made. The camera really walks around the cloth.
3. **One night.** The home page runs from nine in the evening to dawn. Light, music and mood follow the three parts of a real performance.
4. **Nothing is stock.** Puppets are drawn and carved by code (`scripts/puppets`), music is synthesised in the browser, the kingdom is built from its real block data.

## Colour

| Token   | Value     | Role                                           |
| ------- | --------- | ---------------------------------------------- |
| `lamp`  | `#FFF0C8` | hottest point of the cloth                     |
| `cloth` | `#F2B45A` | lit cotton, page colour in front               |
| `ember` | `#C4691F` | falloff toward the edges                       |
| `ink`   | `#1C0B04` | shadows and text in front                      |
| `house` | `#140805` | the dark room behind the screen                |
| `gold`  | `#E4B04A` | gilded leather, text accents behind the screen |
| `hem`   | `#A3201A` | the red border of the cloth, the one accent    |

Neutral text behind the screen is `#F8E9CB`. Dawn swaps `cloth` for a pale rose and blue. The painted puppets use the traditional stepped colours (red, blue, green, gold) and only appear behind the screen.

## Type

- **Inknut Antiqua** (OFL), 900 and 700: names and headings. Its strokes look cut with a chisel, like the leather. Never below 24 px.
- **Commissioner** (OFL, variable, slight flare): everything people read or press. A calm humanist sans whose flared ends echo the display face.

Body 18 to 20 px, line length under 68 characters, sentence case, no uppercase labels, no eyebrow labels above headings.

## Shape and layout

- Corners are cut, not rounded: 2 px radius on frames, none on strips. Pointed leaf shapes come from the puppets, never from CSS decoration.
- Career entries are long narrow strips tied by two cords, like a palm-leaf manuscript (lontar).
- The navigation is the banana trunk (debog) at the foot of the screen, where the puppets are planted.
- Sections differ on purpose: symmetric opening, a walk around the stage, two-column scenes that mirror each other, a full-width game scene, an open-air 3D scene, a list, strips, and a quiet centred ending.

## Motion

- The lamp follows the pointer, so every shadow answers the visitor. That is the main interaction and it is always on.
- Scrolling moves the show. No scroll hijacking.
- Big moves happen once each: the walk behind the screen, the dye spreading through the cloth, the cloth rising on the kingdom.
- `prefers-reduced-motion` and the "Hold still" control stop flicker, sway, camera travel and marching. The page stays complete without any of it, and without WebGL.

## Reasons (R-31)

- Orange cloth and black shapes: that is what a kelir lit by an oil lamp looks like.
- Split title around the tree: Ram and dan are three letters each, the tree of life stands in the middle of the screen before every show.
- Emblems on the tree: each fruit is a project, so the opening picture is also the map of the site.
- Dark theme only behind the screen: that side of a theatre is dark.
