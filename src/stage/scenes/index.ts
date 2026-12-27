import type { Stage } from "../stage";
import type { Scene } from "../types";

type Create = (root: HTMLElement, stage: Stage) => Scene;

/** Scene modules by the name used in data-scene, loaded when a page has them. */
export const SCENES: Record<string, () => Promise<{ create: Create }>> = {
  overture: () => import("./overture"),
  behind: () => import("./behind"),
  ogmo: () => import("./ogmo"),
  nouveau: () => import("./nouveau"),
  battle: () => import("./battle"),
  dye: () => import("./dye"),
  kingdom: () => import("./kingdom"),
  row: () => import("./row"),
  closing: () => import("./closing"),
  figure: () => import("./figure"),
};
