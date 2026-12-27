import { clamp, damp, lerp, smooth, wobble } from "../math";
import { POSES } from "../puppets/poses";
import { Puppet } from "../puppets/puppet";
import type { Frame } from "../types";
import type { FoeKind } from "./kinds";
import type { Arena, Knight } from "./knight";

type State = "walk" | "windup" | "strike" | "rest" | "hurt" | "gone";

/** One bug on the cloth: walks in, winds up, strikes, and flies off when beaten. */
export class Foe {
  readonly puppet: Puppet;
  lives: number;
  state: State = "walk";
  /** Seconds in the current state. */
  private clock = 0;
  private push = 0;
  private bulk = 1;
  private x: number;

  constructor(
    readonly kind: FoeKind,
    arena: Arena
  ) {
    this.puppet = new Puppet(kind.puppet, { flip: true, z: 0.05 });
    this.puppet.turn(POSES[kind.puppet] ?? {});
    this.lives = kind.lives;
    this.x = arena.right + arena.size * 1.15;
  }

  private go(state: State) {
    this.state = state;
    this.clock = 0;
  }

  get finished() {
    return this.state === "gone" && this.clock > 1.5;
  }

  /** Returns true when a blow of this foe lands on the knight. */
  update(frame: Frame, arena: Arena, knight: Knight): boolean {
    const { dt, time } = frame;
    const { kind, puppet } = this;
    const { size } = arena;
    this.clock += dt;
    if (this.state === "gone") return (this.rise(arena), false);
    const gap = this.x - knight.x;
    const close = size * (kind.flies ? 0.24 : 0.5 + (this.bulk - 1) * 0.3);
    let lands = false;
    this.push = damp(this.push, 0, 5, dt);
    this.x += this.push * dt;
    if (kind.grows) this.bulk = clamp(this.bulk + dt * 0.035, 0.8, 1.6);
    if (this.state === "walk") {
      this.x -= Math.sign(gap - close) * kind.speed * size * dt;
      if (Math.abs(gap - close) < size * 0.06) this.go("windup");
    } else if (this.state === "windup" && this.clock > kind.windup) {
      this.go("strike");
    } else if (this.state === "strike" && this.clock > 0.16) {
      lands = Math.abs(gap) < close + size * 0.16;
      this.push = size * 0.9;
      this.go("rest");
    } else if (this.state === "rest" && this.clock > kind.rest) this.go("walk");
    else if (this.state === "hurt" && this.clock > 0.5) this.go("walk");
    this.x = Math.max(this.x, knight.x + size * 0.1);

    const air = kind.flies ? size * (0.62 + wobble(time * 1.7, 4) * 0.16) : 0;
    const dive = this.state === "strike" ? size * 0.12 : 0;
    puppet.scale = ((size * kind.tall) / kind.units) * this.bulk;
    puppet.x = this.x;
    puppet.y = arena.ground - air + dive;
    this.pose(time);
    return lands;
  }

  private pose(time: number) {
    const { puppet, kind, state, clock } = this;
    const base = POSES[kind.puppet];
    puppet.opacity = state === "hurt" ? 0.6 + 0.35 * Math.sin(time * 45) : 1;
    puppet.rotation =
      state === "hurt" ? 0.16 : wobble(time * 1.6, kind.units) * 0.03;
    if (kind.flies) {
      const beat = Math.sin(time * 34) * 24;
      puppet.turn({ wingF: beat, wingR: -beat * 0.8 });
      return;
    }
    const raise = state === "windup" ? smooth(0, kind.windup * 0.7, clock) : 0;
    const shake = raise * Math.sin(time * 38) * 3;
    const hit = state === "strike" ? 1 : 0;
    const lift = lerp(base.armF_upper, -150, raise) * (1 - hit) + hit * -62;
    puppet.turn({
      armF_upper: lift + shake,
      armF_fore: lerp(base.armF_fore, -30, Math.max(raise, hit)),
      armR_upper: base.armR_upper + wobble(time * 2, 3) * 12,
    });
  }

  /** Circles that can be hit, as x, y, radius in pixels. */
  targets(): [number, number, number][] {
    const hit = this.puppet.entry.hit ?? [];
    return hit.map(([x, y, r]) => {
      const [px, py] = this.puppet.point("body", x, y);
      return [px, py, r * this.puppet.scale];
    });
  }

  strike(size: number) {
    if (this.state === "hurt" || this.state === "gone") return false;
    this.lives -= 1;
    this.push = size * 1.5;
    if (this.kind.grows) this.bulk *= 0.84;
    this.go(this.lives > 0 ? "hurt" : "gone");
    return true;
  }

  /** Beaten foes fly to the lamp, so their shadow grows until it dissolves. */
  private rise({ size }: Arena) {
    const p = smooth(0, 1.4, this.clock);
    const { puppet, kind } = this;
    const base = ((size * kind.tall) / kind.units) * this.bulk;
    puppet.scale = base * (1 + p * p * 5);
    puppet.x = this.x + p * size * 0.5;
    puppet.y -= p * size * 0.02;
    puppet.z = 0.05 + p * 0.6;
    puppet.rotation = p * 1.1;
    puppet.opacity = 1 - smooth(0.35, 1, p);
  }
}
