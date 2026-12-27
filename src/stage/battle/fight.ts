import type { Frame, SceneContext } from "../types";
import { Foe } from "./foe";
import { BILL, KINDS, PETALS, type BattleState } from "./kinds";
import { Knight, type Arena, type Input } from "./knight";

/** Slower than this the blade only touches. In knight heights per second. */
const SHARP = 1.5;

/** One performance of the flower battle: six bugs, five petals. */
export class Fight {
  readonly knight = new Knight();
  foe: Foe | null = null;
  phase: BattleState["phase"] = "idle";
  private petals = PETALS;
  private turn = 0;
  private wait = 0;
  private seconds = 0;

  start(arena: Arena) {
    this.phase = "play";
    this.petals = PETALS;
    this.turn = 0;
    this.seconds = 0;
    this.wait = 2.2;
    this.foe = null;
    this.knight.enter(arena);
  }

  stop() {
    this.phase = "idle";
    this.foe = null;
  }

  get puppets() {
    const { foe, knight } = this;
    return foe ? [foe.puppet, knight.puppet] : [knight.puppet];
  }

  state(): BattleState {
    const kind = this.foe?.kind;
    return {
      phase: this.phase,
      foe: kind?.name ?? "",
      says: kind?.says ?? "",
      lives: Math.max(0, this.foe?.lives ?? 0),
      full: kind?.lives ?? 0,
      petals: this.petals,
      beaten: this.turn,
      seconds: Math.round(this.seconds),
    };
  }

  update(context: SceneContext, arena: Arena, input: Input) {
    const { frame } = context;
    if (this.phase !== "play") return;
    this.seconds += frame.dt;
    this.knight.update(frame, arena, input);
    this.nextFoe(frame, arena);
    const { foe, knight } = this;
    if (!foe) return;
    const lands = foe.update(frame, arena, knight);
    if (this.touches(foe) && foe.strike(arena.size)) {
      const [x, y] = knight.tip;
      context.ripple(x, y, foe.lives > 0 ? 0.9 : 1.8);
      context.sound(foe.lives > 0 ? "hit" : "gong", { pan: 0.3 });
    } else if (lands && knight.hurt <= 0) {
      knight.hurt = 1;
      this.petals -= 1;
      context.ripple(...knight.chest, 1);
      context.sound("parry", { pan: -0.3 });
      if (this.petals <= 0) this.phase = "lost";
    }
  }

  private nextFoe(frame: Frame, arena: Arena) {
    if (this.foe?.finished) {
      this.foe = null;
      this.turn += 1;
      this.wait = 0.5;
      if (this.turn === BILL.length) this.phase = "won";
    }
    if (this.foe || this.phase !== "play") return;
    this.wait -= frame.dt;
    if (this.wait <= 0) this.foe = new Foe(KINDS[BILL[this.turn]], arena);
  }

  private touches(foe: Foe) {
    const { speed, tip, grip } = this.knight;
    if (speed < SHARP) return false;
    const [ax, ay] = grip;
    const dx = tip[0] - ax;
    const dy = tip[1] - ay;
    const long = dx * dx + dy * dy || 1;
    return foe.targets().some(([x, y, r]) => {
      const t = ((x - ax) * dx + (y - ay) * dy) / long;
      const k = Math.min(1, Math.max(0, t));
      return Math.hypot(ax + dx * k - x, ay + dy * k - y) < r + 4;
    });
  }
}
