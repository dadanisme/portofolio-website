export type Strike =
  | "keprak"
  | "cempala"
  | "gong"
  | "coin"
  | "hit"
  | "parry"
  | "whoosh"
  | "wax"
  | "page";

export type Act = 0 | 1 | 2 | 3;

export interface Gamelan {
  start(): Promise<void>;
  stop(): void;
  setAct(act: Act): void;
  setIntensity(value: number): void;
  strike(
    kind: Strike,
    options?: { gain?: number; pan?: number; pitch?: number }
  ): void;
  readonly running: boolean;
  dispose(): void;
}

/** [hz, amp, decay s, attack s, start s, glide-from hz] */
export type Tone = [number, number, number, number?, number?, number?];
/** [start s, decay s, amp, centre hz, q, sweep-to hz, attack s] */
export type Noise = [number, number, number, number, number, number?, number?];

export interface Recipe {
  len: number;
  rate: number;
  tones: Tone[];
  noise?: Noise[];
  vibrato?: [hz: number, cents: number];
  release?: number;
}
