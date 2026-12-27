import { smooth } from "../math";
import type { SceneContext, View } from "../types";

interface Path {
  /** Sideways and downward shift behind the cloth, to make room for words. */
  panX: number;
  panY: number;
  /** Extra distance behind the cloth. */
  out?: number;
}

/** Puts the camera at an angle on its circle around the cloth. */
export function circle(view: View, theta: number, path: Path) {
  const side = 0.5 - 0.5 * Math.cos(theta);
  view.theta = theta;
  view.reach = 1 + side * (path.out ?? 0.62) + Math.sin(theta) ** 2 * 0.3;
  view.panX = side * path.panX;
  view.panY = side * path.panY;
  return side;
}

const SECONDS = 1.7;

/** Walks the camera around the cloth when a section asks for its back side. */
export class Turn {
  /** 0 front, 1 behind, 2 front again after the full circle. */
  private at = 0;

  update(root: HTMLElement, context: SceneContext, here: number, panX = 0) {
    const { frame, view, cue } = context;
    const asked = root.dataset.side === "back";
    if (asked && here < 0.45)
      root.dispatchEvent(new CustomEvent("stage:left", { bubbles: true }));
    const goal = asked && here >= 0.45 ? 1 : this.at > 0 ? 2 : 0;
    const step = frame.dt / (frame.still ? 0.5 : SECONDS);
    this.at = Math.min(this.at + step, goal);
    if (this.at >= 2) this.at = 0;
    if (!this.at) return;
    const part = this.at % 1;
    const whole = Math.floor(this.at);
    let turned = whole + smooth(0, 1, part);
    if (frame.still) {
      cue.dim = this.at === 1 ? 0 : Math.sin(part * Math.PI);
      turned = whole + (part > 0.5 ? 1 : 0);
    }
    circle(view, turned * Math.PI, { panX, panY: 0.12 });
  }
}
