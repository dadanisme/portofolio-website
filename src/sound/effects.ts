import { gong } from "./instruments";
import type { Noise, Recipe, Strike, Tone } from "./types";

const clang = (
  at: number,
  freqs: number[],
  amp: number,
  decay: number
): Tone[] =>
  freqs.map(
    (f, i): Tone => [
      f,
      amp / (1 + i * 0.45),
      decay / (1 + i * 0.25),
      0.0015,
      at,
    ]
  );

const membrane = (
  f: number,
  decay: number,
  slap: number,
  slapHz: number
): Recipe => ({
  len: decay * 1.6,
  rate: 32000,
  tones: [
    [f, 1, decay, 0.004, 0, f * 1.45],
    [f * 1.59, 0.3, decay * 0.5],
    [f * 2.3, 0.12, decay * 0.3],
  ],
  noise: [[0, 0.035, slap, slapHz, 0.8]],
});

export const kendang = {
  dhah: (): Recipe => membrane(92, 0.6, 0.35, 500),
  tung: (): Recipe => membrane(196, 0.28, 0.35, 900),
  tak: (): Recipe => membrane(330, 0.09, 1.6, 1900),
};

const flutter = (): Noise[] =>
  [0, 0.045, 0.082, 0.125, 0.185, 0.26].map(
    (at, i): Noise => [at, 0.035, 1 - i * 0.14, 1500 + (i % 3) * 600, 1.4]
  );

const sizzle = (): Noise[] => [
  [0, 0.7, 0.35, 3200, 1.1, 2200, 0.06],
  ...Array.from(
    { length: 26 },
    (_, i): Noise => [
      0.02 + i * 0.022 + Math.random() * 0.02,
      0.008,
      Math.random() * 0.9,
      1800 + Math.random() * 2000,
      3.5,
    ]
  ),
];

export const STRIKE_GAIN: Record<Strike, number> = {
  keprak: 0.68,
  cempala: 0.68,
  gong: 0.4,
  coin: 0.26,
  hit: 0.6,
  parry: 0.44,
  whoosh: 0.34,
  wax: 0.22,
  page: 0.36,
};

export const effects: Record<Strike, () => Recipe> = {
  keprak: () => ({
    len: 0.5,
    rate: 32000,
    tones: [
      ...clang(0, [640, 1130, 1790, 2710, 3490], 0.5, 0.16),
      ...clang(0.048, [705, 1220, 1930, 2930], 0.38, 0.12),
    ],
    noise: [
      [0, 0.04, 1.2, 2800, 0.8],
      [0.048, 0.05, 0.9, 2400, 0.8],
    ],
  }),
  cempala: () => ({
    len: 0.45,
    rate: 32000,
    tones: [
      [178, 1, 0.16, 0.002, 0, 230],
      [437, 0.55, 0.08],
      [712, 0.25, 0.045],
      [1180, 0.1, 0.025],
    ],
    noise: [[0, 0.025, 1, 1100, 0.9]],
  }),
  gong,
  coin: () => ({
    len: 0.8,
    rate: 32000,
    tones: [...clang(0, [2093, 2981, 4230], 0.6, 0.45), [2101, 0.3, 0.4]],
    noise: [[0, 0.008, 0.3, 3800, 1]],
  }),
  hit: () => ({
    len: 0.4,
    rate: 32000,
    tones: [
      [104, 1, 0.18, 0.003, 0, 210],
      [262, 0.45, 0.07],
    ],
    noise: [
      [0, 0.07, 2.2, 850, 0.7],
      [0.004, 0.025, 1.4, 2200, 1],
    ],
  }),
  parry: () => ({
    len: 0.7,
    rate: 32000,
    tones: [...clang(0, [931, 1487, 2546, 3710], 0.6, 0.38), [944, 0.3, 0.32]],
    noise: [[0, 0.02, 1, 3000, 0.9]],
  }),
  whoosh: () => ({
    len: 0.75,
    rate: 32000,
    tones: [],
    noise: [
      [0, 0.22, 1, 260, 2.2, 1500, 0.22],
      [0.05, 0.2, 0.4, 700, 1.5, 2400, 0.2],
    ],
  }),
  wax: () => ({ len: 0.9, rate: 32000, tones: [], noise: sizzle() }),
  page: () => ({
    len: 0.45,
    rate: 32000,
    tones: [[150, 0.15, 0.08, 0.01]],
    noise: flutter(),
  }),
};
