import { clamp, damp, smooth } from "../math";
import type { Puppet } from "../puppets/puppet";
import type { Box, Frame, SceneContext } from "../types";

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

const SECONDS = 1.7;

/** Walks the camera around the cloth when a section asks for its back side. */
export class Turn {
  /** 0 front, 1 behind, 2 front again after the full circle. */
  private at = 0;

  update(root: HTMLElement, context: SceneContext, here: number, pan = 0) {
    const { frame, view, cue } = context;
    const asked = root.dataset.side === "back";
    if (asked && here < 0.45)
      root.dispatchEvent(new CustomEvent("stage:left", { bubbles: true }));
    const goal = asked && here >= 0.45 ? 1 : this.at > 0 ? 2 : 0;
    const step = frame.dt / (frame.still ? 0.5 : SECONDS);
    this.at = Math.min(Math.max(this.at, 0) + step, Math.max(goal, 0));
    if (this.at >= 2) this.at = 0;
    const part = this.at % 1;
    const whole = Math.floor(this.at);
    if (frame.still) {
      cue.dim = this.at === 1 || this.at === 0 ? 0 : Math.sin(part * Math.PI);
      view.theta = (whole + (part > 0.5 ? 1 : 0)) * Math.PI;
    } else view.theta = (whole + smooth(0, 1, part)) * Math.PI;
    const side = 0.5 - 0.5 * Math.cos(view.theta);
    view.reach = 1 + side * 0.62 + Math.sin(view.theta) ** 2 * 0.3;
    view.panX = side * pan;
    view.panY = side * 0.12;
    return side;
  }
}
