import { clamp, damp, lerp, smooth, wobble } from "../math";
import { reach } from "../puppets/bones";
import { POSES, TALL } from "../puppets/poses";
import { Puppet } from "../puppets/puppet";
import type { Frame } from "../types";

export interface Arena {
  ground: number;
  /** Height of the knight in pixels. */
  size: number;
  left: number;
  right: number;
}

export interface Input {
  left: boolean;
  right: boolean;
  /** Counts up with every press of the strike key. */
  strikes: number;
  /** False while the keyboard is in charge. */
  aim: boolean;
}

type Point = [number, number];
const SWING = 0.34;

/** The knight. His front hand follows the pointer, or swings on a key press. */
export class Knight {
  readonly puppet = new Puppet("ksatria", { z: 0.045 });
  x = 0;
  hurt = 0;
  hand: Point = [0, 0];
  tip: Point = [0, 0];
  /** Speed of the blade's tip in knight heights per second. */
  speed = 0;
  private seen = 0;
  private swing = SWING;
  private last: Point = [0, 0];
  private blade: number;

  constructor() {
    const { parts, s } = this.puppet.entry;
    this.blade = parts.keris.o[1] + parts.keris.r[3] / s;
    this.puppet.turn(POSES.ksatria);
  }

  enter(arena: Arena) {
    this.x = arena.left * 0.7;
    this.hurt = 0;
    this.swing = SWING;
  }

  update(frame: Frame, arena: Arena, input: Input) {
    const { dt, pointer, time } = frame;
    const { size } = arena;
    this.hurt = Math.max(0, this.hurt - dt);
    if (input.strikes !== this.seen) {
      this.seen = input.strikes;
      this.swing = 0;
    }
    this.swing = Math.min(SWING, this.swing + dt);
    const step = (Number(input.right) - Number(input.left)) * size * 1.15 * dt;
    const follow = input.aim && pointer.live;
    if (follow) {
      const want = pointer.x - size * 0.42;
      const pull = damp(this.x, want, 3.4, dt) - this.x;
      this.x += clamp(pull, -size * 1.3 * dt, size * 1.3 * dt);
    } else this.x += step;
    this.x = clamp(this.x, arena.left, arena.right);
    const { puppet } = this;
    puppet.scale = size / TALL.ksatria;
    puppet.x = this.x;
    puppet.y = arena.ground;
    puppet.z = 0.045;
    puppet.opacity = this.hurt > 0 ? 0.55 + 0.4 * Math.sin(time * 40) : 1;
    puppet.rotation = -this.hurt * 0.25 + wobble(time * 1.2, 2) * 0.01;
    puppet.turn({ armR_upper: 28 + wobble(time * 1.4, 6) * 8 });
    this.aim(follow ? [pointer.x, pointer.y] : this.arc(arena), frame, size);
  }

  private aim(at: Point, { dt }: Frame, size: number) {
    const ease = 1 - Math.exp(-26 * dt);
    this.hand = [
      lerp(this.hand[0], at[0], ease),
      lerp(this.hand[1], at[1], ease),
    ];
    reach(this.puppet, "F", this.hand[0], this.hand[1], 1);
    const tip = this.puppet.point("keris", 0, this.blade);
    const moved = Math.hypot(tip[0] - this.last[0], tip[1] - this.last[1]);
    const now = dt > 0 ? moved / dt / size : 0;
    this.speed = lerp(this.speed, now, 0.6);
    this.last = this.tip;
    this.last = tip;
    this.tip = tip;
  }

  /** The path of the hand for one stroke from the keyboard. */
  private arc({ size, ground }: Arena): Point {
    const p = smooth(0, 1, this.swing / SWING);
    const angle = lerp(-1.25, 0.55, p);
    const long = size * 0.4;
    const guard = this.swing >= SWING ? 1 : 0;
    const x = this.x + Math.cos(guard ? -0.5 : angle) * long + size * 0.08;
    const y = ground - size * 0.64 + Math.sin(guard ? -0.5 : angle) * long;
    return [x, y];
  }

  /** Where blows land on him. */
  get chest(): Point {
    const { puppet } = this;
    return [puppet.x, puppet.y - 640 * puppet.scale];
  }

  get grip(): Point {
    return this.puppet.point("keris", 0, 0);
  }
}
