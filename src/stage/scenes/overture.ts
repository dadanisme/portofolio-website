import { outBack, smooth, wobble } from "../math";
import { Puppet } from "../puppets/puppet";
import type { Scene, SceneContext } from "../types";

const LETTERS = ["l0", "l1", "l2", "l3", "l4", "l5"];
const TREE_HEIGHT = 1608;

/** The tree of life stands between Ram and dan, then leaves to start the show. */
export function create(root: HTMLElement): Scene {
  const tree = new Puppet("kayon", { z: 0.05 });
  const letters = LETTERS.map((part) => {
    const puppet = new Puppet("nama", { z: 0.07 }, [part]);
    return { puppet, part, sway: 0, speed: 0 };
  });
  const treeBox = root.querySelector("[data-part=tree]")!;
  const words = [...root.querySelectorAll("[data-part=word]")];
  const at = letters[0].puppet.entry.j;
  const fruit = root.querySelector<HTMLElement>("[data-part=fruit]");
  let age = 0;

  function placeTree({ frame, box, spot }: SceneContext, exit: number) {
    const b = box(treeBox);
    const rise = frame.still ? 1 : outBack(smooth(0, 1.5, age));
    const go = exit * exit;
    tree.scale = b.h / TREE_HEIGHT;
    tree.x = b.x + go * frame.width * 0.62;
    tree.y = b.y + b.h / 2 + (1 - rise) * 40 - go * frame.height * 0.35;
    tree.yaw = frame.still ? 0 : wobble(frame.time * 0.5, 3) * 0.05 + go * 7.5;
    tree.rotation = frame.still ? 0 : wobble(frame.time * 0.6, 8) * 0.006 + go;
    tree.z = 0.05 + (1 - smooth(0, 1.2, age)) * 0.3 + go * 0.4;
    spot.x = b.x;
    spot.y = b.y;
    spot.radius = b.h * 0.6;
    spot.strength = 0.25 * (1 - exit);
  }

  function placeWord(element: Element, group: typeof letters, c: SceneContext) {
    const { frame, box } = c;
    const b = box(element);
    const xs = group.map((l) => at[l.part][0]);
    const parts = group.map((l) => l.puppet.entry.parts[l.part]);
    const scale0 = group[0].puppet.entry.s;
    const left = xs[0] + parts[0].o[0];
    const last = parts.length - 1;
    const right = xs[last] + parts[last].o[0] + parts[last].r[2] / scale0;
    const scale = b.w / (right - left);
    group.forEach((letter, i) => {
      const { puppet } = letter;
      const n = letters.indexOf(letter);
      const drop = frame.still ? 1 : outBack(smooth(0.25 + n * 0.09, 1.1 + n * 0.09, age));
      const px = b.x - b.w / 2 + (xs[i] - left) * scale;
      const py = b.y + b.h / 2;
      if (!frame.still && frame.pointer.live) {
        const dx = frame.pointer.x - px;
        const dy = frame.pointer.y - (py - b.h * 0.4);
        const close = Math.exp(-(dx * dx + dy * dy) / (b.h * b.h * 0.7));
        letter.speed += frame.pointer.vx * close * 0.0021;
      }
      letter.speed += (-letter.sway * 70 - letter.speed * 3.4) * frame.dt;
      letter.sway += letter.speed * frame.dt;
      puppet.scale = scale;
      puppet.x = px;
      puppet.y = py + (1 - drop) * b.h * 0.6;
      puppet.opacity = smooth(0.2 + n * 0.09, 0.7 + n * 0.09, age);
      puppet.rotation = frame.still ? 0 : letter.sway * 0.12 + wobble(frame.time * 0.8, n) * 0.008;
      puppet.yaw = letter.sway * 0.9;
      puppet.z = 0.07 + (1 - drop) * 0.12;
    });
  }

  return {
    puppets: [...letters.map((l) => l.puppet), tree],
    update(context) {
      const { frame, box } = context;
      const b = box(root);
      if (!b.near) return false;
      age += frame.dt;
      const exit = smooth(0.62, 0.98, b.progress);
      placeTree(context, frame.still ? 0 : exit);
      words.forEach((w, i) =>
        placeWord(w, letters.slice(i * 3, i * 3 + 3), context)
      );
      if (fruit) fruit.style.opacity = String(1 - smooth(0.55, 0.66, b.progress));
      return true;
    },
  };
}
