import { damp, spring, wobble } from "../math";
import { extent } from "../puppets/extent";
import { POSES } from "../puppets/poses";
import { Puppet } from "../puppets/puppet";
import type { Box, Frame, Scene, Spot } from "../types";
import { stay } from "./stay";

/** What a figure does with its limbs when it is called, in degrees. */
const GREET: Record<string, Record<string, number>> = {
  guru: { armF_upper: -16, armF_fore: -12 },
  satria: { armF_upper: -20, armF_fore: -16 },
  celeng: { ear: -14 },
};

/** Value and speed of something on a spring. */
type Sprung = [number, number];

function actorFor(mark: HTMLElement) {
  const puppet = new Puppet(mark.dataset.puppet!);
  const link = mark.closest("a") ?? mark;
  const pose = POSES[puppet.id] ?? {};
  puppet.turn(pose);
  const step: Sprung = [0, 0];
  const nod: Sprung = [0, 0];
  return { mark, link, puppet, pose, step, nod, called: false };
}
type Actor = ReturnType<typeof actorFor>;

/** Grows a little and nods. Only the figure itself moves, never its neighbours. */
function answer(actor: Actor, { still, dt }: Frame) {
  const { puppet, pose, step, nod, called } = actor;
  actor.step = still ? [0, 0] : spring(...step, called ? 1 : 0, 130, 17, dt);
  actor.nod = still ? [0, 0] : spring(...nod, 0, 95, 7, dt);
  for (const [part, angle] of Object.entries(GREET[puppet.id] ?? {}))
    puppet.turn({ [part]: (pose[part] ?? 0) + angle * actor.step[0] });
}

/** A soft light behind the called figure that glides on to the next one. */
function follow(glow: Spot, to: Box | null, { still, dt }: Frame) {
  if (to) {
    const jump = still || glow.strength < 0.02;
    const ease = (from: number, goal: number) =>
      jump ? goal : damp(from, goal, 7, dt);
    glow.x = ease(glow.x, to.x);
    glow.y = ease(glow.y, to.y);
    glow.radius = ease(glow.radius, to.h * 0.8);
  }
  const goal = to ? 0.28 : 0;
  glow.strength = still ? goal : damp(glow.strength, goal, 5, dt);
}

/** The other projects stand planted in a row. The one you point at answers. */
export function create(root: HTMLElement): Scene {
  const marks = [...root.querySelectorAll<HTMLElement>("[data-puppet]")];
  const cast = marks.map(actorFor);
  const glow: Spot = { x: 0, y: 0, radius: 1, strength: 0 };
  const abort = new AbortController();
  cast.forEach((actor, i) => {
    const call = (called: boolean) => () => {
      if (called && !actor.called) actor.nod[1] += i % 2 ? 0.55 : -0.55;
      actor.called = called;
      window.dispatchEvent(new Event("stage:wake"));
    };
    const { signal } = abort;
    actor.link.addEventListener("pointerenter", call(true), { signal });
    actor.link.addEventListener("pointerleave", call(false), { signal });
    actor.link.addEventListener("focus", call(true), { signal });
    actor.link.addEventListener("blur", call(false), { signal });
  });

  return {
    puppets: cast.map((c) => c.puppet),
    update({ frame, box, mood, spot }) {
      const b = box(root);
      if (!b.near) return false;
      const { enter, leave } = stay(b, frame);
      if (enter > 0 && !root.dataset.night) {
        mood.name = "dawn";
        mood.amount = 1;
      }
      const { time, still, height } = frame;
      cast.forEach((actor, i) => {
        const { mark, puppet } = actor;
        answer(actor, frame);
        const m = box(mark);
        const view = Math.abs(m.y) - m.h / 2 < height / 2;
        puppet.hidden = !view || leave >= 1;
        if (!view) return;
        const { top, foot, width } = extent(puppet);
        const size = Math.min(m.h / (foot - top), (m.w * 1.12) / width);
        puppet.scale = size * (1 + actor.step[0] * 0.045);
        puppet.x = m.x;
        puppet.y = m.y + m.h / 2 - foot * puppet.scale;
        puppet.z = 0.05;
        const sway = still ? 0 : wobble(time * 0.7, i * 1.7);
        // A broad figure would tip over with the nod of a slim one.
        const slim = Math.min(1, (foot - top) / width);
        puppet.rotation = sway * 0.008 + actor.nod[0] * slim ** 2;
        puppet.yaw = still ? 0 : wobble(time * 0.5, i) * 0.1;
      });
      const chosen = cast.find((c) => c.called);
      follow(glow, chosen ? box(chosen.mark) : null, frame);
      if (glow.strength > 0.001) Object.assign(spot, glow);
      return true;
    },
    dispose: () => abort.abort(),
  };
}
