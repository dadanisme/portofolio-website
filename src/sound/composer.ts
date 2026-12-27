import { TONES, toneIndex } from "./tuning";
import type { Act } from "./types";

interface Pathet {
  /** Preference for tones 1 2 3 5 6. */
  weight: number[];
  kenong: number[];
  gong: number[];
}

export const PATHET: Record<Act, Pathet> = {
  0: { weight: [0.3, 3.5, 0.2, 1, 3], kenong: [2, 6, 5, 2], gong: [2, 2, 6] },
  1: {
    weight: [2.8, 0.5, 0.05, 4, 0.4],
    kenong: [5, 1, 5, 2],
    gong: [5, 5, 1],
  },
  2: { weight: [0.8, 2, 2.8, 0.05, 3], kenong: [3, 6, 2, 3], gong: [6, 6, 2] },
  3: { weight: [2.8, 1, 2.2, 0.1, 2], kenong: [1, 3, 6, 1], gong: [1, 6] },
};

/** Gatra contours as degree offsets from the goal tone they end on. */
const CONTOURS = [
  [2, 1, 2, 0],
  [3, 2, 1, 0],
  [1, 2, 1, 0],
  [-3, -2, -1, 0],
  [0, 0, 1, 0],
  [-1, 0, 1, 0],
  [1, 0, -1, 0],
  [2, 3, 1, 0],
];

const LOW = 3;
const HIGH = 11;

export function createComposer(random: () => number) {
  const themes = new Map<Act, { goal: number[]; shape: number[] }>();
  let previous = 7;
  let lastShape = -1;

  const pick = <T>(list: T[]): T => list[Math.floor(random() * list.length)];

  const weighted = (weight: number[]): number => {
    let r = random() * weight.reduce((a, b) => a + b, 0);
    const i = weight.findIndex((w) => (r -= w) <= 0);
    return TONES[Math.max(0, i)];
  };

  const goalFor = (act: Act, slot: number): number => {
    const { weight, kenong, gong } = PATHET[act];
    if (slot === 7) return pick(gong);
    if (slot % 2) return kenong[(slot - 1) / 2];
    return weighted(
      weight.map((w, i) => (toneIndex(previous) === i ? w * 0.15 : w))
    );
  };

  const place = (tone: number, high: boolean): number => {
    const index = TONES.indexOf(tone);
    const centre = high ? 9 : 6;
    const near = (d: number) => Math.abs(d - previous) + Math.abs(d - centre);
    return (
      [index, index + 5, index + 10]
        .filter((d) => d > LOW && d < HIGH)
        .sort((a, b) => near(a) - near(b))[0] ?? index + 5
    );
  };

  const contour = (act: Act, goal: number): number => {
    const { weight } = PATHET[act];
    const scored = CONTOURS.map((c, i) => {
      const notes = c.map((o) => goal + o);
      const fits = notes.every((d) => d >= LOW && d <= HIGH);
      const tone = notes.reduce((sum, d) => sum + weight[toneIndex(d)], 0);
      return {
        i,
        score: fits
          ? tone -
            Math.abs(notes[0] - previous) * 1.3 +
            random() * 3 -
            (i === lastShape ? 5 : 0)
          : -99,
      };
    });
    return scored.sort((a, b) => b.score - a.score)[0].i;
  };

  return {
    /** Returns gatra number `count` (eight to a gongan) as four balungan degrees. */
    next(act: Act, count: number): number[] {
      const slot = count % 8;
      const gongan = Math.floor(count / 8);
      let theme = themes.get(act);
      if (!theme) themes.set(act, (theme = { goal: [], shape: [] }));
      const fresh =
        theme.goal[slot] === undefined || (gongan > 1 && random() < 0.22);
      if (fresh) theme.goal[slot] = goalFor(act, slot);
      const goal = place(theme.goal[slot], gongan % 3 === 2 && slot < 6);
      if (fresh) theme.shape[slot] = contour(act, goal);
      let notes = CONTOURS[theme.shape[slot]].map((o) => goal + o);
      if (notes.some((d) => d < LOW || d > HIGH))
        notes = CONTOURS[contour(act, goal)].map((o) => goal + o);
      previous = goal;
      lastShape = theme.shape[slot];
      return notes;
    },
  };
}
