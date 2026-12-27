import { smooth, wobble } from "../math";
import { Puppet } from "../puppets/puppet";
import type { Scene } from "../types";
import { Eased, stay } from "./stay";

/** Tip of the rod below the base plate, in the figures' own units. */
const ROD = 95;

/** The other projects stand planted in a row. The one you point at steps out. */
export function create(root: HTMLElement): Scene {
  const cast = [...root.querySelectorAll<HTMLElement>("[data-puppet]")].map(
    (mark) => {
      const puppet = new Puppet(mark.dataset.puppet!);
      const link = mark.closest("a") ?? mark;
      const top = Object.values(puppet.entry.parts)[0].o[1];
      return { mark, link, puppet, top, out: new Eased(), called: false };
    }
  );
  const abort = new AbortController();
  for (const actor of cast) {
    const call = (called: boolean) => () => {
      actor.called = called;
      window.dispatchEvent(new Event("stage:wake"));
    };
    const { signal } = abort;
    actor.link.addEventListener("pointerenter", call(true), { signal });
    actor.link.addEventListener("pointerleave", call(false), { signal });
    actor.link.addEventListener("focus", call(true), { signal });
    actor.link.addEventListener("blur", call(false), { signal });
  }

  return {
    puppets: cast.map((c) => c.puppet),
    update(context) {
      const { frame, box, mood, spot } = context;
      const b = box(root);
      if (!b.near) return false;
      const { enter, leave } = stay(b, frame);
      if (enter > 0) {
        mood.name = "dawn";
        mood.amount = 1;
      }
      const { time, still, height } = frame;
      const chosen = cast.find((c) => c.called);
      cast.forEach(({ mark, puppet, top, out, called }, i) => {
        const m = box(mark);
        const view = Math.abs(m.y) - m.h / 2 < height / 2;
        puppet.hidden = !view || leave >= 1;
        out.to(called ? 1 : 0, 9, frame);
        if (!view) return;
        const size = m.h / (ROD - top);
        const lift = out.value;
        puppet.scale = size * (1 + lift * 0.1);
        puppet.x = m.x;
        puppet.y = m.y + m.h / 2 - ROD * size - lift * m.h * 0.07;
        puppet.z = 0.05 + (chosen && !called ? 0.09 : 0) * smooth(0, 1, enter);
        puppet.opacity = 1 - (chosen && !called ? 0.18 : 0);
        const sway = still ? 0 : wobble(time * 0.7, i * 1.7);
        puppet.rotation = sway * (0.008 + lift * 0.02);
        puppet.yaw = still ? 0 : wobble(time * 0.5, i) * 0.1 + lift * sway * 0.4;
        if (called) Object.assign(spot, { x: m.x, y: m.y, radius: m.h * 0.8 });
      });
      spot.strength = chosen ? 0.5 : 0;
      return true;
    },
    dispose: () => abort.abort(),
  };
}
