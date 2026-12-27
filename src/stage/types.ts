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

export interface Spot {
  x: number;
  y: number;
  radius: number;
  strength: number;
}

/** What a scene asks of the lamp: a pull in pixels, and 0 to 1 darkness. */
export interface Cue {
  x: number;
  y: number;
  dim: number;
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

/** Paints whatever stands behind a lifted cloth, in drawing buffer pixels. */
export type Backdrop = (width: number, height: number) => void;

export interface SceneContext {
  frame: Frame;
  view: View;
  mood: Mood;
  dye: Dye;
  spot: Spot;
  cue: Cue;
  /** How far the cloth is raised, in pixels. */
  lift: { value: number };
  /** The painter, and the colour at the top edge of what it paints. */
  backdrop: { draw: Backdrop | null; tint: string };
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

/** A scene in place, with the text blocks the light must keep readable. */
export interface Placed {
  scene: Scene;
  texts: Element[];
}
