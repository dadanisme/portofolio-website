import { clamp, invert } from "../math";
import type { AtlasEntry } from "./atlas";
import type { Puppet } from "./puppet";

export interface Bone {
  part: string;
  parent: string | null;
  at: [number, number];
  angle: number;
  stretch: number;
  shown: boolean;
}

const LIMB = /^arm([A-Z])_(upper|fore)$/;

function place(part: string, entry: AtlasEntry): Pick<Bone, "parent" | "at"> {
  const joint = (name: string): [number, number] => {
    const [x = 0, y = 0] = entry.j[name] ?? [];
    return [x, y];
  };
  const body = "body" in entry.parts ? "body" : null;
  const limb = LIMB.exec(part);
  if (limb && limb[2] === "upper")
    return { parent: body, at: joint(`shoulder${limb[1]}`) };
  if (limb) return { parent: `arm${limb[1]}_upper`, at: joint("elbow") };
  if (part === "keris" || part === "gada")
    return { parent: "armF_fore", at: joint("hand") };
  if (part.startsWith("head"))
    return { parent: body, at: joint(part.replace("head", "neck")) };
  if (part !== body && part in entry.j)
    return { parent: body, at: joint(part) };
  return { parent: null, at: [0, 0] };
}

export function bonesFor(entry: AtlasEntry): Bone[] {
  return entry.order.map((part) => ({
    part,
    ...place(part, entry),
    angle: 0,
    stretch: 1,
    shown: true,
  }));
}

/**
 * Two-bone reach: bends one arm so the hand lands on a world point.
 * bend = 1 or -1 picks the side the elbow points to.
 */
export function reach(
  puppet: Puppet,
  side: string,
  wx: number,
  wy: number,
  bend = 1
) {
  const upper = puppet.bone(`arm${side}_upper`);
  const fore = puppet.bone(`arm${side}_fore`);
  if (!upper || !fore) return;
  const { elbow, hand } = puppet.entry.j;
  const a = Math.hypot(elbow[0], elbow[1]);
  const b = Math.hypot(hand[0], hand[1]);
  const [lx, ly] = invert(puppet.root(), wx, wy);
  const dx = lx - upper.at[0];
  const dy = ly - upper.at[1];
  const d = clamp(Math.hypot(dx, dy), Math.abs(a - b) + 4, a + b - 2);
  const aim = Math.atan2(-dx, dy);
  const inner = Math.acos(clamp((a * a + d * d - b * b) / (2 * a * d), -1, 1));
  const outer = Math.acos(clamp((b * b + d * d - a * a) / (2 * b * d), -1, 1));
  upper.angle = aim + inner * bend;
  fore.angle = -(inner + outer) * bend;
}
