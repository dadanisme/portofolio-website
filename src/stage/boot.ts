import { compiled } from "./gl/program";
import { Stage } from "./stage";

/** Builds the stage, or resolves to null when this browser cannot draw it. */
export async function boot(canvas: HTMLCanvasElement): Promise<Stage | null> {
  const gl = canvas.getContext("webgl2", {
    alpha: false,
    antialias: true,
    depth: true,
    powerPreference: "high-performance",
  });
  if (!gl) return null;
  try {
    const stage = new Stage(canvas, gl);
    await compiled(gl);
    return stage;
  } catch (error) {
    console.warn(
      "The stage could not be built, showing the still page.",
      error
    );
    return null;
  }
}
