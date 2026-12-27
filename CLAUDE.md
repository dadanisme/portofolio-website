# CLAUDE.md

Guidance for AI agents and people who work on this repository. Read `DESIGN.md` before any visual change.

## Commands

```bash
bun dev           # development server
bun run build     # production build
bun run check     # typecheck, ESLint and Prettier, run this before a commit
bun run format    # let Prettier fix the formatting
```

`main` deploys to https://www.muhammadramdan.com through Vercel.

## What this is

A portfolio staged as a night of Javanese shadow theatre. One WebGL2 canvas (the stage) lies behind ordinary HTML. The HTML is complete without it: text, links and pictures are rendered on the server, and flat pictures stand in for the puppets when the stage cannot draw.

```
src/
  app/            pages, metadata, sitemap, robots
  components/     HTML, by area (home, work, programme, chrome, media, stage)
  content/        every text, number and picture list
  stage/          the theatre, plain TypeScript without React
  sound/          a gamelan synthesised with Web Audio
  styles/         one CSS file per part of the page
public/
  puppets/        sheets drawn by scripts/puppets
  stills/         flat pictures of the same figures
  kingdom/        voxel model of the Minecraft world
  work/           pictures and clips of the projects
scripts/puppets/  Python that draws the puppets
```

## How the stage works

- `components/stage/stage-host.tsx` loads `stage/director.ts` after the page is readable. The director looks for `data-scene="name"` and starts the module of that name from `stage/scenes`.
- A scene never owns the layout. It measures HTML boxes marked `data-part="..."` each frame and puts its puppets there. Move a box in CSS and the shadow follows.
- `data-read` marks text on the cloth. The shader keeps the cloth light behind it, so contrast holds. Every text on the cloth needs it.
- Coordinates are CSS pixels from the centre of the view, y down. The cloth is at z = 0, the lamp behind it.
- `scenes/walk.ts` moves the camera around the cloth. Only write to `view` while the camera is really moving, because all near scenes share it.
- State on `<html>`: `data-stage="on|off"`, `data-motion="still"`. Everything that moves must respect `frame.still`.
- Events: `stage:wake` (draw at full rate), `stage:sound` (one strike), `sound:start` (wake the orchestra, only during a click), `troupe:call`, `battle:start`, `battle:stop`, `battle:state`.

## Conventions

- `page.tsx` files are server components. Interactive parts live in their own client component.
- At most 150 lines per file, kebab-case names, `@/` for `src/`.
- Colours come from the tokens in `app/globals.css`. Display type never below 24 px.
- Controls are real buttons and links with a visible focus, and at least 44 px high on touch.
- Comments explain a reason, not what the next line does.

## Before you publish

Typecheck, lint and build must pass. Look at the changed page at 390 and 1440 px, with a keyboard, with reduced motion and without WebGL. The console must stay empty.
