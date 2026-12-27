import { smooth } from "../math";
import type { Scene } from "../types";
import { stay } from "./stay";

/** Indigo runs through the cloth from the first frame of the game outward. */
export function create(root: HTMLElement): Scene {
  const from = root.querySelector("[data-part=vat]") ?? root;
  return {
    puppets: [],
    update({ frame, box, dye, spot, cue }) {
      const b = box(root);
      if (!b.near) return false;
      const { enter, t, leave } = stay(b, frame);
      const origin = box(from);
      const far = Math.hypot(frame.width, frame.height);
      const spread = smooth(0.3, 1, enter) * 0.72 + smooth(0, 0.12, t) * 0.5;
      const wet = spread > 0.98 ? "yes" : "no";
      if (root.dataset.wet !== wet) root.dataset.wet = wet;
      if (enter <= 0.3) return true;
      dye.amount = 1;
      dye.x = origin.x;
      dye.y = origin.y * (1 - leave);
      dye.radius = 40 + spread * far;
      cue.x = -frame.width * 0.08 * Math.min(1, enter);
      spot.x = origin.x;
      spot.y = origin.y;
      spot.radius = origin.w * 0.62;
      spot.strength = 0.6 * smooth(0.5, 1, enter);
      return true;
    },
  };
}
