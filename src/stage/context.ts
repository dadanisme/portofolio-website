import type { Box, Frame, SceneContext } from "./types";

type Tools = Pick<SceneContext, "ripple" | "sound"> & {
  box: (element: Element) => Box;
};

/** The empty stage at the start of a frame. Scenes write their wishes on it. */
export function clearStage(frame: Frame, tools: Tools): SceneContext {
  return {
    frame,
    view: { theta: 0, reach: 1, panX: 0, panY: 0 },
    mood: { name: "night", amount: 0 },
    dye: { x: 0, y: 0, radius: 0, amount: 0 },
    spot: { x: 0, y: 0, radius: 1, strength: 0 },
    cue: { x: 0, y: 0, dim: 0 },
    lift: { value: 0 },
    backdrop: { draw: null, tint: "" },
    ...tools,
  };
}
