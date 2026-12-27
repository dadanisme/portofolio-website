import { createComposer } from "./composer";
import type { Mixer } from "./mixer";
import { playBeat } from "./parts";
import type { Act } from "./types";

export function createConductor(
  mixer: Mixer,
  random: () => number = Math.random
) {
  const composer = createComposer(random);
  const balungan: number[] = [];
  /* Enter eight beats before a gong, as a short opening. */
  let beats = 24;
  let time = 0;
  let act: Act = 0;
  let target = 0;
  let intensity = 0;

  const refill = (): void => {
    while (balungan.length < 8)
      balungan.push(...composer.next(act, (beats + balungan.length) / 4));
  };

  return {
    setAct(next: Act): void {
      if (next === act) return;
      act = next;
      balungan.length = Math.min(balungan.length, 4 - (beats % 4));
    },
    setIntensity(value: number): void {
      target = Math.min(1, Math.max(0, value || 0));
    },
    /** Restart the pulse at `at` after a pause, keeping the place in the gongan. */
    cue(at: number): void {
      time = at;
    },
    scheduleUntil(horizon: number): void {
      while (time < horizon) {
        intensity += Math.max(-0.1, Math.min(0.1, target - intensity));
        const beat = 60 / ((act === 3 ? 44 : 47) + 13 * intensity);
        refill();
        playBeat(
          {
            index: beats % 32,
            gongan: Math.floor(beats / 32),
            act,
            intensity,
            balungan,
          },
          (name, offset, note) => {
            const jitter = (random() - 0.5) * 0.018;
            const gain = note.gain * (0.88 + random() * 0.24);
            mixer.play(name, Math.max(time, time + offset * beat + jitter), {
              ...note,
              gain,
            });
          }
        );
        balungan.shift();
        beats++;
        time += beat;
      }
    },
  };
}
