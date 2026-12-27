import { effects, kendang } from "./effects";
import {
  gender,
  gong,
  kempul,
  kenong,
  kethuk,
  saron,
  slenthem,
  suling,
} from "./instruments";
import { render } from "./render";
import type { Recipe } from "./types";

export type Bank = Map<string, AudioBuffer>;
type Job = [string, () => Recipe];

const span = (
  name: string,
  make: (d: number) => Recipe,
  from: number,
  to: number
): Job[] =>
  Array.from(
    { length: to - from + 1 },
    (_, i): Job => [name + (from + i), () => make(from + i)]
  );

const core: Job[] = [
  ["gong", gong],
  ["kethuk", kethuk],
  ...span("saron", saron, 3, 17),
  ...span("slenthem", slenthem, -2, 7),
  ...span("gender", gender, 3, 17),
  ...span("kenong", kenong, 3, 12),
  ...span("kempul", kempul, -2, 7),
];

const extra: Job[] = [
  ...Object.entries(kendang),
  ...Object.entries(effects).filter(([name]) => name !== "gong"),
  ...span("suling", suling, 8, 17),
];

async function fill(bank: Bank, jobs: Job[]): Promise<void> {
  let next = 0;
  const worker = async (): Promise<void> => {
    while (next < jobs.length) {
      const [name, make] = jobs[next++];
      bank.set(name, await render(make()));
    }
  };
  await Promise.all([worker(), worker(), worker(), worker()]);
}

export function loadBank(): {
  bank: Bank;
  ready: Promise<void>;
  complete: Promise<void>;
} {
  const bank: Bank = new Map();
  const ready = fill(bank, core);
  return { bank, ready, complete: ready.then(() => fill(bank, extra)) };
}
