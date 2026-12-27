import { Stage } from "./stage";

export interface Booted {
  stage: Stage;
}

export function boot(canvas: HTMLCanvasElement): Booted | null {
  const gl = canvas.getContext("webgl2", {
    alpha: false,
    antialias: true,
    depth: true,
    powerPreference: "high-performance",
  });
  if (!gl) return null;
  try {
    return { stage: new Stage(canvas, gl) };
  } catch (error) {
    console.warn("The stage could not be built, showing the still page.", error);
    return null;
  }
}
