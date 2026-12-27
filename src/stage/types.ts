import type { Puppet } from "./puppets/puppet";

export interface Frame {
  dt: number;
  time: number;
  width: number;
  height: number;
  /** Typical size of the view, for scale decisions. */
  unit: number;
  narrow: boolean;
  /** 0 in front of the screen, 1 behind it. */
  side: number;
  still: boolean;
  pointer: { x: number; y: number; vx: number; vy: number; live: boolean };
}

export interface View {
  theta: number;
  reach: number;
  panX: number;
  panY: number;
}

export interface Mood {
  name: "night" | "storm" | "dawn" | "day";
  amount: number;
}

export interface Dye {
  x: number;
  y: number;
  radius: number;
  amount: number;
}

export interface Box {
  x: number;
  y: number;
  w: number;
  h: number;
  /** 0 when the box's top meets the bottom of the view, 1 when it has left. */
  progress: number;
  near: boolean;
}

export interface SceneContext {
  frame: Frame;
  view: View;
  mood: Mood;
  dye: Dye;
  spot: { x: number; y: number; radius: number; strength: number };
  lift: { value: number };
  box(element: Element): Box;
  ripple(x: number, y: number, strength?: number): void;
  sound(name: string, options?: { gain?: number; pan?: number }): void;
}

export interface Scene {
  puppets: Puppet[];
  /** Return false when the scene is off screen and needs no drawing. */
  update(context: SceneContext): boolean;
  dispose?(): void;
}
