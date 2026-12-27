import { clamp, damp, smooth } from "../math";
import type { Puppet } from "../puppets/puppet";
import type { Box, Frame } from "../types";

export interface Stay {
  /** 0 when the section peeks in at the foot of the view, 1 when it fills it. */
  enter: number;
  /** Progress while the section is held in place. */
  t: number;
  /** 0 until the section starts to leave at the top, 1 when it is gone. */
  leave: number;
  /** 1 while the section owns the view. */
  here: number;
}

/** Where the visitor is in a section that may be taller than the view. */
export function stay(b: Box, { height }: Frame): Stay {
  const top = b.y - b.h / 2 + height / 2;
  const travel = Math.max(0, b.h - height);
  const enter = 1 - clamp(top / height);
  const leave = clamp((-top - travel) / height);
  const t = travel ? clamp(-top / travel) : enter;
  return { enter, t, leave, here: Math.min(enter, 1 - leave) };
}

interface Mark {
  x: number;
  y: number;
  scale: number;
  z?: number;
}

/** Brings a puppet from the lamp to its mark: huge and soft, then sharp. */
export function arrive(p: Puppet, to: Mark, show: number, from: number) {
  const late = 1 - show;
  p.x = to.x + from * late;
  p.y = to.y;
  p.scale = to.scale * (1 + late * 0.9);
  p.z = (to.z ?? 0.05) + late * 0.5;
  p.opacity = smooth(0, 0.35, show);
  p.hidden = show <= 0;
}

/** Eases a stored number toward a goal; jumps when motion is off. */
export class Eased {
  constructor(public value = 0) {}

  to(goal: number, rate: number, { dt, still }: Frame) {
    this.value = still ? goal : damp(this.value, goal, rate, dt);
    return this.value;
  }
}
