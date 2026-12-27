import { KingdomPass } from "../kingdom/pass";
import { lerp, smooth } from "../math";
import type { Stage } from "../stage";
import type { Frame, Scene } from "../types";
import { Eased, stay } from "./stay";

const MODELS = ["/kingdom/kingdom-lite.vox", "/kingdom/kingdom-full.vox"];

/** Wide views hold the words beside the islands; others scroll them past. */
const BESIDE = "(min-width: 900px) and (min-height: 600px)";

/** The cloth rises and the real blocks stand behind it, at sunrise. */
export function create(root: HTMLElement, stage: Stage): Scene {
  let pass: KingdomPass | null = null;
  const yaw = new Eased(-0.45);
  const near = new Eased(0);
  const beside = window.matchMedia(BESIDE);

  function wake({ width }: Frame) {
    if (pass) return;
    pass = new KingdomPass(stage.renderer.gl);
    const rich = width >= 900 && !saveData();
    pass
      .load(MODELS[rich ? 1 : 0])
      .then(() => (root.dataset.model = "ready"))
      .catch(() => (root.dataset.model = "missing"));
  }

  return {
    puppets: [],
    update({ frame, box, lift, backdrop, mood }) {
      const b = box(root);
      if (!b.near) return false;
      wake(frame);
      const { enter, t, leave } = stay(b, frame);
      if (enter <= 0) return true;
      const { width, height, still, time } = frame;
      lift.value = leave > 0 ? -(1 - leave) * height : enter * height;
      mood.name = "dawn";
      mood.amount = smooth(0.2, 0.5, t);
      const asked = Number(root.dataset.yaw ?? 0);
      const drift = still ? 0 : Math.sin(time * 0.12) * 0.04;
      yaw.to(lerp(-0.42, 0.16, t) + drift + asked, 5, frame);
      near.to(smooth(-0.2, 0.7, t), 5, frame);
      const dawn = lerp(0.08, 1, smooth(0, 0.8, t));
      const far = Math.max(1, (0.85 * height) / width);
      if (enter >= 1) backdrop.tint = dawn > 0.5 ? "#dfa69c" : "#5b4d68";
      backdrop.draw = (across, down) =>
        pass?.draw({
          ...{ width: across, height: down, dawn, time, yaw: yaw.value },
          pitch: lerp(0.32, 0.23, near.value) + (far - 1) * 0.22,
          distance: far * lerp(1400, 980, near.value),
          centre: [40, 78, 10],
          shiftX: beside.matches ? 0.3 : 0,
          shiftY: 0.02,
        });
      return true;
    },
    dispose() {
      pass?.dispose();
    },
  };
}

function saveData() {
  const link = (navigator as { connection?: { saveData?: boolean } })
    .connection;
  return link?.saveData === true;
}
