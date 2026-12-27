import { clamp, smooth, wobble } from "../math";
import { POSES, TALL } from "../puppets/poses";
import { Puppet } from "../puppets/puppet";
import type { Box, Scene, SceneContext } from "../types";
import { Army } from "./army";
import { arrive, stay } from "./stay";

/** The visitor walks once around the cloth and finds out who moves it all. */
export function create(root: HTMLElement): Scene {
  const knight = new Puppet("ksatria", { z: 0.05 });
  const ogre = new Puppet("cakil", { z: 0.05, flip: true });
  const room = { room: true, casts: false } as const;
  const band = new Puppet("gamelan", { ...room, z: 1.1, shade: 0.75 });
  const army = new Army(root);
  const first = root.querySelector("[data-part=arrive]")!;
  const last = root.querySelector("[data-part=depart]")!;
  knight.turn(POSES.ksatria);
  ogre.turn(POSES.cakil);

  /** The words pull the camera: away as they come, back when they are gone. */
  function camera({ frame, view, cue, box }: SceneContext) {
    const { height, still, narrow } = frame;
    const edge = (b: Box, side: number) =>
      (b.y + (side * b.h) / 2) / height + 0.5;
    const away = 1 - (edge(box(first), -1) - 0.92) / 0.98;
    const home = 1 - (edge(box(last), 1) + 0.8) / 0.88;
    if (away <= 0 || home >= 1) return 0;
    if (still) {
      const cut = (at: number) => 1 - clamp(Math.abs(at - 0.8) / 0.12);
      cue.dim = Math.max(cut(away), cut(home));
      view.theta = away > 0.8 && home < 0.8 ? Math.PI : 0;
    } else view.theta = (smooth(0, 1, away) + smooth(0, 1, home)) * Math.PI;
    const side = 0.5 - 0.5 * Math.cos(view.theta);
    view.reach = 1 + side * 0.78 + Math.sin(view.theta) ** 2 * 0.36;
    view.panX = side * (narrow ? 0 : 0.36);
    view.panY = side * (narrow ? 0.42 : 0.3);
    return side;
  }

  function fight({ frame }: SceneContext, show: number) {
    const { width, height, unit, time, still } = frame;
    const beat = still ? 0 : time;
    const size = Math.min(unit * 0.62, width * 0.72);
    const y = height / 2 - unit * 0.02;
    const step = Math.sin(beat * 0.9) * unit * 0.03;
    const x = Math.min(width * 0.25, unit * 0.42);
    const scale = size / TALL.ksatria;
    arrive(knight, { x: -x + step, y, scale }, show, -240);
    arrive(ogre, { x: x + step, y, scale }, show, 240);
    knight.rotation = wobble(beat * 0.8, 1) * 0.03;
    ogre.rotation = wobble(beat * 0.9, 5) * 0.045;
    knight.turn({ armF_upper: -30 + wobble(beat * 1.4, 2) * 16 });
    ogre.turn({ armF_fore: -108 + wobble(beat * 1.7, 3) * 22 });
  }

  return {
    puppets: [knight, ogre, band, ...army.puppets],
    update(context) {
      const { frame, box } = context;
      const b = box(root);
      if (!b.near) return false;
      const { enter, leave } = stay(b, frame);
      const side = camera(context);
      const show = smooth(0.5, 0.95, enter) * (1 - smooth(0, 0.45, leave));
      fight(context, show);
      const { unit, height } = frame;
      const open = side > 0.001;
      band.hidden = !open;
      band.scale = unit * 0.00056;
      band.x = -unit * 0.8;
      band.y = height * 0.5 + unit * 0.075;
      band.flip = true;
      army.update(frame, open);
      return true;
    },
  };
}
