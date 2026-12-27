import { Stage } from "./stage";

/** Builds the stage, or returns null when this browser cannot draw it. */
export function boot(canvas: HTMLCanvasElement): Stage | null {
  const gl = canvas.getContext("webgl2", {
    alpha: false,
    antialias: true,
    depth: true,
    powerPreference: "high-performance",
  });
  if (!gl) return null;
  try {
    return new Stage(canvas, gl);
  } catch (error) {
    console.warn(
      "The stage could not be built, showing the still page.",
      error
    );
    return null;
  }
}
