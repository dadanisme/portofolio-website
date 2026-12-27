import { lerp, smooth, spring, wobble } from "../math";
import { POSES, TALL } from "../puppets/poses";
import { Puppet } from "../puppets/puppet";
import type { Scene, SceneContext } from "../types";
import { arrive, stay } from "./stay";
import { Turn } from "./walk";

const GOODS = ["struk", "koin", "surat", "padi", "ponsel"];
const PERIOD = 1.25;

/** Everything a family spends drops into one money box. */
export function create(root: HTMLElement): Scene {
  const boar = new Puppet("celeng");
  const family = new Puppet("keluarga", { flip: true });
  const goods = GOODS.map((part) => new Puppet("uang", {}, [part]));
  const landed = GOODS.map(() => true);
  const marks = {
    boar: root.querySelector("[data-part=boar]")!,
    family: root.querySelector("[data-part=family]")!,
  };
  const turn = new Turn();
  let clock = 0;
  let squash = 0;
  let speed = 0;
  family.turn(POSES.keluarga);

  function drop({ frame, sound }: SceneContext, show: number, size: number) {
    const { still, dt, unit } = frame;
    if (!still && show > 0.9) clock += dt;
    const [sx, sy] = boar.point(
      "body",
      ...(boar.entry.j.slot as [number, number])
    );
    goods.forEach((item, i) => {
      const cycle = PERIOD * GOODS.length;
      const p = still ? 0.2 + i * 0.13 : ((clock + i * PERIOD) % cycle) / cycle;
      const fall = Math.min(p * 2.1, 1);
      const side = i % 2 ? 1 : -1;
      const drift = side * unit * (0.12 + 0.05 * i);
      const y = sy - unit * 0.62 * (1 - fall * fall);
      item.x = lerp(sx + drift, sx, smooth(0.2, 1, fall));
      item.y = y;
      item.rotation = (1 - fall) * side * 1.1 + wobble(p * 9, i) * 0.12;
      item.yaw = (1 - fall) * side * 1.6;
      item.z = 0.05 + (1 - fall) * 0.3;
      item.scale = size * lerp(1.15, 0.5, smooth(0.6, 1, fall));
      item.opacity = show * smooth(0, 0.12, fall) * (1 - smooth(0.94, 1, fall));
      item.hidden = item.opacity < 0.02;
      if (fall >= 1 && !landed[i]) {
        speed += 5;
        sound("coin", { gain: 0.5, pan: -0.3 });
      }
      landed[i] = fall >= 1;
    });
    [squash, speed] = spring(squash, speed, 0, 160, 9, dt);
  }

  return {
    puppets: [...goods, boar, family],
    update(context) {
      const { frame, box } = context;
      const b = box(root);
      if (!b.near) return false;
      const { enter, leave, here } = stay(b, frame);
      const show = smooth(0.25, 0.85, enter) * (1 - smooth(0.1, 0.7, leave));
      const { time, still, width } = frame;
      const pig = box(marks.boar);
      const kin = box(marks.family);
      const size = pig.h / TALL.celeng;
      const wing = width * 0.2;
      const foot = pig.y + pig.h / 2;
      arrive(boar, { x: pig.x, y: foot, scale: size }, show, -wing);
      const tall = kin.h / TALL.keluarga;
      const floor = kin.y + kin.h / 2;
      arrive(family, { x: kin.x, y: floor, scale: tall }, show, wing);
      const sway = still ? 0 : wobble(time * 0.9, 4);
      boar.rotation = sway * 0.008 + squash * 0.05;
      boar.y += Math.abs(squash) * size * 26;
      boar.turn({ ear: sway * 9 + squash * 60 });
      family.rotation = still ? 0 : wobble(time * 0.7, 9) * 0.006;
      family.turn({ arm: -102 + sway * 14 });
      drop(context, show, size * 0.85);
      turn.update(root, context, here, frame.narrow ? 0 : -0.38);
      return true;
    },
  };
}
