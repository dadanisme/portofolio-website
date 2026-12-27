import { clamp, smooth, wobble } from "../math";
import { hasPuppet } from "../puppets/atlas";
import { extent } from "../puppets/extent";
import { POSES } from "../puppets/poses";
import { Puppet } from "../puppets/puppet";
import type { Box, Frame, Scene, SceneContext } from "../types";
import { arrive } from "./stay";
import { circle } from "./walk";

/** Height of the figure on the back side, as a share of the view's unit. */
const BEHIND = 0.56;

/**
 * One character for an inner page. It stands in the box marked "figure", and
 * waits beside the lamp when the words marked "behind" come up.
 */
export function create(root: HTMLElement): Scene {
  const mark = root.querySelector<HTMLElement>("[data-part=figure]");
  const back = root.querySelector("[data-part=behind]");
  const id = mark?.dataset.puppet ?? "";
  if (!mark || !hasPuppet(id)) return { puppets: [], update: () => false };
  const puppet = new Puppet(id);
  if (POSES[id]) puppet.turn(POSES[id]);
  const { top, foot, width: girth } = extent(puppet);
  let age = 0;

  /** Stands the figure on its feet: x and y are the middle of the sole. */
  function stand(x: number, y: number, tall: number, show: number, from = 0) {
    const scale = tall / (foot - top);
    arrive(puppet, { x, y: y - foot * scale, scale }, show, from);
  }

  function before(m: Box, frame: Frame) {
    const sole = m.y + m.h / 2;
    const passed = 0.5 - sole / frame.height;
    const come = frame.still ? 1 : smooth(0, 1.1, age);
    const show = come * (1 - smooth(0.4, 0.9, passed));
    const tall = Math.min(m.h, (m.w * 1.08 * (foot - top)) / girth);
    stand(m.x, sole, tall, show, frame.width * 0.18);
    return show;
  }

  function behind({ frame, view, cue }: SceneContext, edge: number) {
    const { width, height, unit, narrow, still } = frame;
    const come = still ? 1 : 1 - clamp((edge - 1.3) / 0.3);
    const tall = unit * BEHIND;
    const x = narrow ? width * 0.2 : -Math.min(width * 0.27, unit * 0.5);
    stand(x, height / 2 - unit * 0.02, tall, come);
    let turned = smooth(0, 1, 1 - (edge - 0.82) / 0.5);
    if (still) {
      const half = 1 - clamp((edge - 0.82) / 0.5);
      cue.dim = 1 - clamp(Math.abs(half - 0.5) / 0.3);
      turned = half > 0.5 ? 1 : 0;
    }
    const pan = narrow ? { panX: 0, panY: 0.42 } : { panX: 0.38, panY: 0.12 };
    circle(view, turned * Math.PI, { ...pan, out: narrow ? 0.78 : 0.62 });
  }

  return {
    puppets: [puppet],
    update(context) {
      const { frame, box } = context;
      age += frame.dt;
      const words = back && box(back);
      const edge = words
        ? (words.y - words.h / 2) / frame.height + 0.5
        : Infinity;
      if (edge < 1.6) behind(context, edge);
      else if (!before(box(mark), frame)) return true;
      const { time, still } = frame;
      puppet.rotation = still ? 0 : wobble(time * 0.7, 2) * 0.014;
      puppet.yaw = still ? 0 : wobble(time * 0.4, 5) * 0.12;
      return true;
    },
  };
}
