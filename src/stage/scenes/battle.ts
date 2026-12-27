import type { BattleState } from "../battle/kinds";
import { Fight } from "../battle/fight";
import type { Arena, Input } from "../battle/knight";
import { smooth, wobble } from "../math";
import { POSES, TALL } from "../puppets/poses";
import { Puppet } from "../puppets/puppet";
import type { Scene, SceneContext } from "../types";
import { arrive, stay } from "./stay";

/** Perang Kembang. Until somebody plays, the two fighters circle each other. */
export function create(root: HTMLElement): Scene {
  const fight = new Fight();
  const rival = new Puppet("cakil", { flip: true });
  rival.turn(POSES.cakil);
  const input: Input = { left: false, right: false, strikes: 0, aim: true };
  const abort = new AbortController();
  let wanted: "start" | "stop" | null = null;
  let told = "";

  const keys: Record<string, "left" | "right"> = {
    ArrowLeft: "left",
    ArrowRight: "right",
  };
  const press = (event: KeyboardEvent) => {
    if (fight.phase !== "play" && wanted !== "start") return;
    const down = event.type === "keydown";
    const side = keys[event.key];
    if (side) input[side] = down;
    else if (event.key === " " || event.key === "Enter") {
      if (down && !event.repeat) input.strikes += 1;
    } else return;
    input.aim = false;
    event.preventDefault();
  };
  const { signal } = abort;
  root.addEventListener("keydown", press, { signal });
  root.addEventListener("keyup", press, { signal });
  root.addEventListener("pointermove", () => (input.aim = true), { signal });
  root.addEventListener("battle:start", () => (wanted = "start"), { signal });
  root.addEventListener("battle:stop", () => (wanted = "stop"), { signal });

  function tell() {
    const state: BattleState = fight.state();
    const text = JSON.stringify({ ...state, seconds: 0 });
    if (text === told) return;
    told = text;
    root.dispatchEvent(new CustomEvent("battle:state", { detail: state }));
  }

  function idle({ frame }: SceneContext, arena: Arena, show: number) {
    const { time, still, width, height } = frame;
    const beat = still ? 0.6 : time;
    const near = arena.size * (0.52 + 0.12 * Math.sin(beat * 0.7));
    const scale = arena.size / TALL.ksatria;
    const y = arena.ground;
    // On a phone on its side the words need the left half.
    const mid = height < 480 && width > 600 ? width * 0.17 : 0;
    const { puppet } = fight.knight;
    puppet.opacity = 1;
    arrive(puppet, { x: mid - near, y, scale }, show, -200);
    arrive(rival, { x: mid + near, y, scale }, show, 200);
    puppet.rotation = wobble(beat * 0.9, 1) * 0.04;
    rival.rotation = wobble(beat * 1.1, 4) * 0.05;
    puppet.turn({
      ...POSES.ksatria,
      armF_upper: -30 + wobble(beat * 1.8, 2) * 26,
      armF_fore: -75 + wobble(beat * 2.1, 7) * 24,
    });
    rival.turn({
      armF_upper: -20 + wobble(beat * 1.9, 3) * 24,
      armF_fore: -108 + wobble(beat * 1.6, 9) * 26,
    });
  }

  const scene: Scene = {
    puppets: [],
    update(context) {
      const { frame, box, mood, spot } = context;
      const b = box(root);
      if (!b.near) return false;
      const { enter, leave, here } = stay(b, frame);
      const { height, width, unit } = frame;
      const arena: Arena = {
        // Never lower than the top of the menu.
        ground:
          b.y + b.h / 2 - Math.max(66, unit * (frame.narrow ? 0.17 : 0.09)),
        size: Math.min(height * 0.47, width * 0.58),
        left: -width * 0.42,
        right: width * 0.24,
      };
      if (wanted === "start") fight.start(arena);
      if (wanted === "stop" || (here < 0.4 && fight.phase === "play"))
        fight.stop();
      wanted = null;
      const show = smooth(0.3, 0.9, enter) * (1 - smooth(0.4, 0.95, leave));
      mood.name = "storm";
      mood.amount = show;
      spot.y = arena.ground - arena.size * 0.6;
      spot.radius = arena.size;
      spot.strength = 0.3 * show;
      if (fight.phase === "idle") {
        idle(context, arena, show);
        scene.puppets = [rival, fight.knight.puppet];
      } else {
        fight.update(context, arena, input);
        scene.puppets = fight.puppets;
      }
      tell();
      return true;
    },
    dispose: () => abort.abort(),
  };
  return scene;
}
