import { smooth, wobble } from "../math";
import { hasPuppet } from "../puppets/atlas";
import { POSES } from "../puppets/poses";
import { Puppet } from "../puppets/puppet";
import type { Scene } from "../types";
import { arrive, stay } from "./stay";

/** One character standing in the box marked data-part="figure". */
export function create(root: HTMLElement): Scene {
  const mark = root.querySelector<HTMLElement>("[data-part=figure]");
  const id = mark?.dataset.puppet ?? "";
  if (!mark || !hasPuppet(id)) return { puppets: [], update: () => false };
  const puppet = new Puppet(id);
  if (POSES[id]) puppet.turn(POSES[id]);
  const body = puppet.entry.parts.body ?? Object.values(puppet.entry.parts)[0];
  const top = body.o[1];
  const foot = top + body.r[3] / puppet.entry.s;
  let age = 0;

  return {
    puppets: [puppet],
    update({ frame, box }) {
      const b = box(root);
      if (!b.near) return false;
      age += frame.dt;
      const m = box(mark);
      const { leave } = stay(b, frame);
      const come = frame.still ? 1 : smooth(0, 1.1, age);
      const show = come * (1 - smooth(0.2, 0.9, leave));
      const scale = m.h / (foot - top);
      const y = m.y + m.h / 2 - foot * scale;
      arrive(puppet, { x: m.x, y, scale }, show, frame.width * 0.18);
      const { time, still } = frame;
      puppet.rotation = still ? 0 : wobble(time * 0.7, 2) * 0.014;
      puppet.yaw = still ? 0 : wobble(time * 0.4, 5) * 0.12;
      return true;
    },
  };
}
