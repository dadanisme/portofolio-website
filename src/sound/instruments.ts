import { hz } from "./tuning";
import type { Recipe, Tone } from "./types";

/** [ratio, amp, decay s, attack s] */
type Mode = [number, number, number, number?];

const modal = (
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

export const saron = (degree: number): Recipe => ({
  len: 2.4,
  rate: 32000,
  tones: modal(
    hz(degree),
    [
      [1, 1, 2.2, 0.004],
      [2.76, 0.28, 0.6],
      [5.4, 0.08, 0.2],
      [8.9, 0.02, 0.07],
    ],
    2.4,
    1
  ),
  noise: [[0, 0.025, 0.3, 2400, 0.9]],
});

export const gender = (degree: number): Recipe => ({
  len: 3.4,
  rate: 32000,
  tones: modal(
    hz(degree),
    [
      [1, 1, 3.2, 0.012],
      [2, 0.09, 1, 0.012],
      [2.76, 0.08, 0.5],
      [5.4, 0.012, 0.15],
    ],
    3.2,
    1
  ),
  noise: [[0, 0.02, 0.1, 900, 0.8]],
});

export const slenthem = (degree: number): Recipe => ({
  len: 3.6,
  rate: 16000,
  tones: modal(
    hz(degree),
    [
      [1, 1, 3.6, 0.025],
      [2, 0.14, 1.6, 0.025],
      [2.76, 0.07, 0.6],
    ],
    2.1,
    1
  ),
  noise: [[0, 0.04, 0.12, 400, 0.8]],
});

export const kenong = (degree: number): Recipe => ({
  len: 3,
  rate: 32000,
  tones: modal(
    hz(degree),
    [
      [1, 1, 2.8, 0.006],
      [2.01, 0.26, 1.3],
      [2.74, 0.16, 0.7],
      [3.93, 0.07, 0.35],
      [5.6, 0.03, 0.15],
    ],
    2.8,
    2
  ),
  noise: [[0, 0.03, 0.3, 1600, 0.8]],
});

export const kempul = (degree: number): Recipe => ({
  len: 3.8,
  rate: 16000,
  tones: modal(
    hz(degree),
    [
      [1, 1, 3.6, 0.02],
      [2, 0.5, 2.4, 0.03],
      [3.01, 0.18, 1.1, 0.06],
      [4.2, 0.06, 0.6],
    ],
    3.6,
    2
  ),
  noise: [[0, 0.06, 0.25, 500, 0.7]],
});

export const gong = (): Recipe => ({
  len: 9,
  rate: 16000,
  tones: modal(
    hz(-6),
    [
      [1, 1, 8, 0.035],
      [2.0, 0.75, 6.5, 0.08],
      [3.02, 0.3, 4, 0.35],
      [4.12, 0.14, 2.6, 0.45],
      [5.43, 0.07, 1.6, 0.3],
    ],
    5.9,
    2
  ),
  noise: [[0, 0.12, 0.35, 240, 0.7]],
  release: 2,
});

export const kethuk = (): Recipe => ({
  len: 0.45,
  rate: 16000,
  tones: modal(
    hz(1),
    [
      [1, 1, 0.22, 0.004],
      [1.52, 0.35, 0.12],
      [2.7, 0.15, 0.07],
    ],
    0,
    0
  ),
  noise: [[0, 0.03, 0.4, 700, 1]],
});

export const suling = (degree: number): Recipe => {
  const f = hz(degree);
  return {
    len: 3.2,
    rate: 32000,
    tones: [
      [f, 1, 14, 0.45],
      [f * 2, 0.12, 9, 0.6],
      [f * 3, 0.05, 7, 0.7],
    ],
    noise: [[0, 4, 0.09, f * 2, 3, undefined, 0.3]],
    vibrato: [4.6, 14],
    release: 1.1,
  };
};
