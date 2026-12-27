import type { Note } from "./mixer";
import type { Act } from "./types";

export type Emit = (name: string, beatOffset: number, note: Note) => void;

export interface Beat {
  /** Position in the 32-beat gongan. */
  index: number;
  gongan: number;
  act: Act;
  intensity: number;
  /** balungan[0] sounds on this beat; later entries are still to come. */
  balungan: number[];
}

function colotomy(
  { index, balungan: [note], intensity }: Beat,
  emit: Emit
): void {
  if (index % 4 === 1 || (intensity > 0.6 && index % 4 === 3))
    emit("kethuk", 0, { gain: 0.11, pan: -0.25 });
  if (index % 8 === 7) emit("kenong" + note, 0, { gain: 0.15, pan: 0.35 });
  if (index === 11 || index === 19 || index === 27)
    emit("kempul" + (note - 5), 0, { gain: 0.2, pan: -0.15 });
  if (index === 31) emit("gong", 0.04, { gain: 0.34 });
}

function balunganParts(
  { index, balungan: [note], intensity }: Beat,
  emit: Emit
): void {
  emit("saron" + note, 0, {
    gain: 0.085 + intensity * 0.06,
    pan: 0.2,
    damper: "saron",
    ring: 0.16,
  });
  if (index % 2)
    emit("slenthem" + (note - 5), 0.01, {
      gain: 0.13,
      pan: -0.3,
      damper: "slenthem",
      ring: 0.25,
    });
}

/** Mipil: the pair still to come is stated early so that its second note arrives on time. */
function elaboration(
  { index, act, intensity, balungan }: Beat,
  emit: Emit
): void {
  if (index % 2) return;
  const [now, a, b] = balungan;
  const lift = (a + b) / 2 < 7.5 || act === 3 ? 5 : 0;
  const turn = a === b ? a + 1 : b;
  const cell =
    intensity > 0.45 ? [a, turn, a, a + 1, a, turn, a, b] : [a, turn, a, b];
  const step = 2 / cell.length;
  cell.forEach((degree, i) => {
    if (i === 0 && intensity < 0.2 && index % 8 === 0) return;
    const accent = i % 2 ? 1 : 0.8;
    emit("gender" + Math.min(17, degree + lift), (i + 1) * step, {
      gain: 0.14 * accent,
      pan: -0.05,
      damper: "gender" + (i % 2),
      ring: 0.3,
    });
  });
  emit("gender" + Math.max(3, now - (now > 7 ? 5 : 0)), 0, {
    gain: 0.09,
    pan: -0.2,
    damper: "left",
    ring: 0.4,
  });
  if (intensity > 0.7) {
    [a, a, b, b].forEach((degree, i) =>
      emit("saron" + Math.min(17, degree + 5), (i + 1) * 0.5, {
        gain: 0.06 * intensity,
        pan: 0.45,
        damper: "peking",
        ring: 0.05,
      })
    );
  }
}

const DRUM: Record<string, [string, number]> = {
  b: ["dhah", 0.24],
  p: ["tung", 0.13],
  t: ["tak", 0.08],
};
const CALM = ["......p.....t..b", "........p...p.tb"];
const BUSY = ["b.ptp.btp.ptbpt.", "btp.bptpb.tpbptb"];

function drum({ index, gongan, act, intensity }: Beat, emit: Emit): void {
  if (act === 3 && intensity < 0.4) return;
  const line = (intensity > 0.5 ? BUSY : CALM)[(gongan + (index >> 3)) % 2];
  for (let half = 0; half < 2; half++) {
    const stroke = DRUM[line[(index % 8) * 2 + half]];
    if (stroke)
      emit(stroke[0], half * 0.5, {
        gain: stroke[1] * (0.8 + intensity * 0.5),
        pan: 0.1,
      });
  }
}

function breath(
  { index, gongan, act, intensity, balungan }: Beat,
  emit: Emit
): void {
  const rare = act === 3 ? gongan % 2 === 0 : gongan % 3 === 1;
  if (!rare || intensity > 0.4 || (index !== 8 && index !== 20)) return;
  [
    [2, 0.5],
    [3, 2.3],
    [5, 4.1],
  ].forEach(([ahead, at]) =>
    emit("suling" + Math.max(8, Math.min(17, balungan[ahead] + 5)), at, {
      gain: 0.035,
      pan: 0.25,
      damper: "suling",
      ring: 0.3,
    })
  );
}

export function playBeat(beat: Beat, emit: Emit): void {
  colotomy(beat, emit);
  balunganParts(beat, emit);
  elaboration(beat, emit);
  drum(beat, emit);
  breath(beat, emit);
}
