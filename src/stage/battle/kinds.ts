export interface FoeKind {
  puppet: string;
  name: string;
  /** What this bug does, said when it enters. */
  says: string;
  lives: number;
  /** Height as a share of the knight's height. */
  tall: number;
  /** Units from the ground to the top of the drawing. */
  units: number;
  /** Steps per second, in knight heights. */
  speed: number;
  /** Seconds before a blow lands, and between blows. */
  windup: number;
  rest: number;
  flies?: boolean;
  grows?: boolean;
}

export const KINDS = {
  kutu: {
    puppet: "kutu",
    name: "Off by One",
    says: "Always lands one step away from where it should.",
    lives: 1,
    tall: 0.3,
    units: 290,
    speed: 0.75,
    windup: 0.5,
    rest: 1.6,
    flies: true,
  },
  cakil: {
    puppet: "cakil",
    name: "Race Condition",
    says: "Sometimes strikes before he arrives.",
    lives: 3,
    tall: 0.86,
    units: 962,
    speed: 0.9,
    windup: 0.62,
    rest: 0.9,
  },
  kembar: {
    puppet: "kembar",
    name: "Merge Conflict",
    says: "Two heads, and both are sure they are right.",
    lives: 4,
    tall: 0.96,
    units: 1150,
    speed: 0.5,
    windup: 0.85,
    rest: 1.2,
  },
  gembrot: {
    puppet: "gembrot",
    name: "Memory Leak",
    says: "Grows for as long as nobody stops him.",
    lives: 5,
    tall: 0.72,
    units: 811,
    speed: 0.34,
    windup: 1,
    rest: 1.4,
    grows: true,
  },
} satisfies Record<string, FoeKind>;

export type FoeId = keyof typeof KINDS;

/** Who enters, in order. */
export const BILL: FoeId[] = [
  "kutu",
  "cakil",
  "kutu",
  "kembar",
  "kutu",
  "gembrot",
];

export interface BattleState {
  phase: "idle" | "play" | "won" | "lost";
  foe: string;
  says: string;
  lives: number;
  full: number;
  petals: number;
  beaten: number;
  seconds: number;
}

export const PETALS = 5;
