# muhammadramdan.com

The portfolio of Muhammad Ramdan, staged as one night of Javanese shadow theatre. You sit in front of a lit cloth and see shadows. Then you walk around it and see who moves them.

- **Puppets** are drawn and carved by Python (`scripts/puppets`), then lit in the browser by a small WebGL2 engine without a 3D library (`src/stage`).
- **Music** is a gamelan that plays itself with Web Audio (`src/sound`). It is silent until you start the show or press Sound.
- **The kingdom** is built from the real blocks of a Minecraft world.
- **Without WebGL**, with reduced motion or on paper the site still tells everything.

Built with Next.js, React, TypeScript and Tailwind CSS, by one person and a troupe of AI agents.

## Run it

```bash
bun install
bun dev
```

`bun run check` runs the type checker, ESLint and Prettier. `DESIGN.md` explains the design, `CLAUDE.md` the code.

## Rights

The code is here to read and learn from. The figures, texts and pictures of the projects belong to their owners. Fonts: Inknut Antiqua and Commissioner, both under the SIL Open Font License.

Not an official Minecraft product. Not approved by or associated with Mojang or Microsoft.
