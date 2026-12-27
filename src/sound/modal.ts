import type { Tone } from "./types";

/** [ratio, amp, decay s, attack s] */
type Mode = [number, number, number, number?];

/** Struck bronze: a few partials, some doubled a little off for the beat. */
export const modal = (
  f: number,
  modes: Mode[],
  beat: number,
  twin: number
): Tone[] => [
  ...modes.map(([r, a, d, at]): Tone => [f * r, a, d, at]),
  ...modes
    .slice(0, twin)
    .map(([r, a, d, at]): Tone => [f * r + beat, a * 0.65, d * 0.9, at]),
];
