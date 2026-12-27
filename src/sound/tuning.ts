/** Slendro 1 2 3 5 6 in cents, with the uneven steps of a measured set. */
const CENTS = [0, 231, 474, 717, 955];
const TONE_1_HZ = 138;

export const TONES = [1, 2, 3, 5, 6];

export const toneIndex = (degree: number): number => ((degree % 5) + 5) % 5;

/** Degree 0 is low tone 1; five degrees make an octave. */
export const hz = (degree: number): number =>
  TONE_1_HZ * 2 ** (Math.floor(degree / 5) + CENTS[toneIndex(degree)] / 1200);
