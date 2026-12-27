import { troupe, type Role } from "@/content/site";
import { Puppet } from "../puppets/puppet";
import { floorLevel } from "../renderer";
import type { Frame } from "../types";

interface Soldier {
  role: Role;
  puppet: Puppet;
  phase: number;
  hop: number;
}

const ROWS = 3;
const TALL = 404;

/** One small soldier per agent, marching in three rows across the floor. */
export class Army {
  readonly puppets: Puppet[];
  private soldiers: Soldier[];
  private called: string | undefined;

  constructor(root: HTMLElement) {
    const roles = troupe.flatMap(({ id, count }) =>
      Array.from({ length: count }, () => id)
    );
    this.soldiers = shuffle(roles).map((role, i) => ({
      role,
      phase: (i * 0.37) % 1,
      hop: 0,
      puppet: new Puppet("pasukan", { room: true, casts: false }),
    }));
    this.puppets = this.soldiers.map((s) => s.puppet);
    root.addEventListener("troupe:call", (event) => {
      this.called = (event as CustomEvent<string | undefined>).detail;
    });
  }

  update(frame: Frame, open: boolean) {
    const { unit, time, dt, still, width } = frame;
    const perRow = Math.ceil(this.soldiers.length / ROWS);
    const size = unit * 0.13;
    const gap = Math.max(size * 0.62, (width * 1.25) / perRow);
    const length = gap * perRow;
    this.soldiers.forEach((soldier, i) => {
      const { puppet, role, phase } = soldier;
      puppet.hidden = !open;
      if (!open) return;
      const row = i % ROWS;
      const place = Math.floor(i / ROWS) + row * 0.33;
      const walked = still ? 0 : time * size * 0.42;
      const along = (((place * gap - walked) % length) + length) % length;
      const goal = this.called === role ? 1 : 0;
      soldier.hop += (goal - soldier.hop) * Math.min(1, dt * 8);
      const beat = still ? phase : time * 1.9 + phase;
      const bounce = Math.abs(Math.sin(beat * Math.PI)) * size * 0.04;
      const jump = still ? 0.3 : Math.abs(Math.sin(beat * Math.PI));
      puppet.show(beat % 1 < 0.5 ? role : `${role}_b`);
      puppet.scale = size / TALL;
      puppet.flip = true;
      puppet.x = along - length / 2;
      puppet.z = 1.4 + row * 0.1;
      puppet.y =
        floorLevel(frame) - bounce - soldier.hop * (0.2 + jump * 0.5) * size;
      puppet.shade = 0.82 + soldier.hop * 0.5;
    });
  }
}

/** A fixed shuffle, so roles mix the same way on every visit. */
function shuffle<T>(list: T[]) {
  const out = [...list];
  let seed = 7;
  for (let i = out.length - 1; i > 0; i--) {
    seed = (seed * 16807) % 2147483647;
    const j = seed % (i + 1);
    [out[i], out[j]] = [out[j], out[i]];
  }
  return out;
}
