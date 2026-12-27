---
name: content
description: Use when changing what the portfolio says - projects, career, contact details, the agent counts, pictures, clips or the game download. Explains which file holds what, the writing rules and how to check a change.
---

# Content

Everything the site says lives in `src/content`. Pages only lay it out.

| What                               | File                                                    |
| ---------------------------------- | ------------------------------------------------------- |
| Name, links, e-mail, agents        | `src/content/site.ts`                                   |
| The four main projects             | `src/content/work/headliners.ts`                        |
| Smaller own projects               | `src/content/work/own.ts`                               |
| Client and community work          | `src/content/work/clients.ts`, `more.ts`                |
| Career, education, skills          | `src/content/career.ts`                                 |
| Pictures and clips, with alt texts | `src/content/media.json`, files in `public/work/<slug>` |
| Clips on the Titik Malam scenes    | `src/content/takes.ts`                                  |
| Download of the game               | `src/content/game.ts`                                   |
| Emblems on the tree of life        | `src/content/fruits.ts`                                 |

## Add a project

1. Add a `Work` object to one of the files in `src/content/work`. The type in `types.ts` explains every field.
2. Give it a character: `puppet` is a sheet id from `src/stage/puppets/atlas.json`. New characters are drawn in `scripts/puppets`. Add a flat picture to `public/stills` and its size to `src/content/stills.json`.
3. Put pictures in `public/work/<slug>` as AVIF and WebP in the listed widths, and describe them in `media.json`.
4. Add a share picture, `public/share/<slug>.jpg`, 1200 by 630.

## Rules for the text

- Plain, short English. No em dashes, no marketing words, no numbers without a source.
- Say who did what. Ogmo is team work, client sites belong to the clients.
- Never publish private addresses, player names, guests of a wedding, server addresses or story spoilers of the game.

## Check

`bun run check`, then look at the page in a browser at phone and desktop size.
