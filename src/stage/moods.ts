import { damp } from "./math";
import type { Mood } from "./types";

/** Five stops of cloth colour from unlit to the hot spot, per time of night. */
const RAMPS: Record<Mood["name"], string[]> = {
  night: ["#160803", "#7a3210", "#d27c2c", "#f5c066", "#fff0c8"],
  storm: ["#10060a", "#5c1a20", "#c4512a", "#f39a4c", "#ffe6b2"],
  dawn: ["#2a2030", "#7d5563", "#d99a88", "#f5cfae", "#fff7e6"],
  day: ["#33506f", "#84a8c6", "#c2d8e2", "#f3e6cd", "#fffaf0"],
};

const rgb = (hex: string) =>
  [1, 3, 5].map((i) => parseInt(hex.slice(i, i + 2), 16) / 255);

const TABLE = Object.fromEntries(
  Object.entries(RAMPS).map(([k, v]) => [k, v.flatMap(rgb)])
) as Record<Mood["name"], number[]>;

export class MoodMixer {
  readonly ramp = new Float32Array(TABLE.night);

  update(mood: Mood, dt: number, still: boolean) {
    const from = TABLE.night;
    const to = TABLE[mood.name];
    for (let i = 0; i < this.ramp.length; i++) {
      const goal = from[i] + (to[i] - from[i]) * mood.amount;
      this.ramp[i] = still ? goal : damp(this.ramp[i], goal, 5, dt);
    }
  }
}
