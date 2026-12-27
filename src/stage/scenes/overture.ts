import { outBack, smooth, wobble } from "../math";
import { Puppet } from "../puppets/puppet";
import type { Frame, Scene, SceneContext } from "../types";

const LETTERS = ["l0", "l1", "l2", "l3", "l4", "l5"];
const TREE_HEIGHT = 1609;
/** The letters were cut at 420 units per em; the second word starts here. */
const EM = 420;
const PENS = [0, 1118.4];

/** The tree of life stands between Ram and dan, then leaves to start the show. */
export function create(root: HTMLElement): Scene {
  const tree = new Puppet("kayon", { z: 0.05 });
  const letters = LETTERS.map((part) => {
    const puppet = new Puppet("nama", { z: 0.06 }, [part]);
    return { puppet, part, sway: 0, speed: 0 };
  });
  const treeBox = root.querySelector("[data-part=tree]")!;
  const words = [...root.querySelectorAll("[data-part=word]")];
  const pegs = [...root.querySelectorAll("[data-part=peg]")];
  const fruits = root.querySelector<HTMLElement>("[data-part=fruits]")!;
  const { j: at } = letters[0].puppet.entry;
  let age = 0;
  let em = 0;
  let measured = "";

  function measure({ width, height }: Frame) {
    const size = `${width} ${height}`;
    if (size === measured) return;
    measured = size;
    em = parseFloat(getComputedStyle(words[0]).fontSize);
  }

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

  function push(letter: (typeof letters)[number], c: SceneContext) {
    const { frame } = c;
    const { puppet } = letter;
    if (!frame.still && frame.pointer.live) {
      const dx = frame.pointer.x - puppet.x;
      const dy = frame.pointer.y - (puppet.y - em * 0.35);
      const close = Math.exp(-(dx * dx + dy * dy) / (em * em * 0.5));
      letter.speed += frame.pointer.vx * close * 0.0021;
    }
    letter.speed += (-letter.sway * 70 - letter.speed * 3.4) * frame.dt;
    letter.sway += letter.speed * frame.dt;
  }

  function placeWord(i: number, c: SceneContext, exit: number) {
    const { frame, box } = c;
    const word = box(words[i]);
    const peg = box(pegs[i]);
    const left = word.x - word.w / 2;
    const base = peg.y + peg.h / 2;
    letters.slice(i * 3, i * 3 + 3).forEach((letter, k) => {
      const { puppet } = letter;
      const n = i * 3 + k;
      const t = frame.still ? 1 : smooth(0.2 + n * 0.08, 1 + n * 0.08, age);
      const late = 1 - outBack(t);
      push(letter, c);
      puppet.scale = em / EM;
      puppet.x = left + (at[letter.part][0] - PENS[i]) * puppet.scale;
      puppet.y = base + late * em * 0.3;
      puppet.opacity = smooth(0, 0.5, t) * (1 - exit * 0.9);
      const idle = frame.still ? 0 : wobble(frame.time * 0.8, n) * 0.008;
      puppet.rotation = letter.sway * 0.12 + idle;
      puppet.yaw = letter.sway * 0.9;
      puppet.z = 0.06 + (1 - t) * 0.12 + exit * 0.3;
    });
  }

  return {
    puppets: [...letters.map((l) => l.puppet), tree],
    update(context) {
      const { frame, box } = context;
      const b = box(root);
      if (!b.near) return false;
      measure(frame);
      if (letters.every((l) => l.puppet) && age < 9) age += frame.dt;
      const exit = frame.still ? 0 : smooth(0.6, 0.98, b.progress);
      placeTree(context, exit);
      words.forEach((_, i) => placeWord(i, context, exit));
      const shown = 1 - smooth(0.54, 0.64, b.progress);
      fruits.style.opacity = String(shown);
      fruits.style.visibility = shown > 0 ? "visible" : "hidden";
      return true;
    },
  };
}
