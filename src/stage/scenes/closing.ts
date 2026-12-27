import { smooth, wobble } from "../math";
import { Puppet } from "../puppets/puppet";
import type { Scene } from "../types";
import { Eased, stay } from "./stay";

/** At dawn the tree is planted in the middle again, and the show is over. */
export function create(root: HTMLElement): Scene {
  const tree = new Puppet("kayon");
  const mark = root.querySelector("[data-part=tree]")!;
  const planted = new Eased(0);

  return {
    puppets: [tree],
    update({ frame, box, mood, spot }) {
      const b = box(root);
      if (!b.near) return false;
      const { enter } = stay(b, frame);
      const m = box(mark);
      mood.name = enter > 0.35 ? "day" : "dawn";
      mood.amount = 1;
      const come = planted.to(smooth(0.3, 0.95, enter), 4, frame);
      const late = 1 - come;
      const { time, still, width, height } = frame;
      tree.scale = (m.h / 1609) * (1 + late * 0.5);
      tree.x = m.x + late * width * 0.4;
      tree.y = m.y + m.h / 2 - late * height * 0.12;
      tree.z = 0.05 + late * 0.45;
      tree.rotation = late * 0.6 + (still ? 0 : wobble(time * 0.6, 8) * 0.005);
      tree.yaw = still ? 0 : late * 4 + wobble(time * 0.5, 3) * 0.05;
      tree.opacity = smooth(0, 0.4, come);
      Object.assign(spot, { x: m.x, y: m.y, radius: m.h * 0.7, strength: 0.2 });
      return true;
    },
  };
}
