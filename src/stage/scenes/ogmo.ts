import { smooth, wobble } from "../math";
import { POSES, TALL } from "../puppets/poses";
import { Puppet } from "../puppets/puppet";
import type { Frame, Scene } from "../types";
import { Speech } from "./speech";
import { arrive, Eased, stay } from "./stay";
import { Turn } from "./walk";

const LEAVES = ["w1", "w2", "w3", "w4", "w5"];
/** The teacher's lips, in the figure's own units. */
const MOUTH = [118, -868];

/** The teacher speaks, the words turn into text, the student reads along. */
export function create(root: HTMLElement): Scene {
  const teacher = new Puppet("guru");
  const student = new Puppet("siswa");
  const leaves = LEAVES.map((part) => new Puppet("suara", {}, [part]));
  const marks = {
    teacher: root.querySelector("[data-part=teacher]")!,
    student: root.querySelector("[data-part=student]")!,
  };
  const speech = new Speech(root.querySelector("[data-part=captions]"));
  const turn = new Turn();
  const voice = new Eased();
  const hand = new Eased();
  let show = 0;
  teacher.turn(POSES.guru);
  student.turn(POSES.siswa);

  function talk({ time, still }: Frame) {
    const open = still ? 0 : voice.value * Math.abs(wobble(time * 9, 3)) * 24;
    const sway = still ? 0 : wobble(time * 1.1, 2);
    teacher.turn({
      jaw: open,
      armF_upper: -34 + sway * 5 - voice.value * 8,
      armF_fore: -72 + sway * 9 * (0.4 + voice.value),
    });
    teacher.rotation = sway * 0.008;
    const sign = still ? 0 : wobble(time * 4.2, 8) * hand.value;
    student.turn({
      armF_upper: 78 + sign * 20 - hand.value * 8,
      armF_fore: 74 + sign * 34,
    });
    student.rotation = still ? 0 : wobble(time * 0.7, 6) * 0.006;
  }

  function sound({ time, still }: Frame) {
    const [x, y] = teacher.point("body", MOUTH[0], MOUTH[1]);
    leaves.forEach((leaf, i) => {
      const wave = still ? 0.6 : 0.5 + 0.5 * Math.sin(time * 7 - i * 1.15);
      leaf.x = x;
      leaf.y = y;
      leaf.z = 0.05 + i * 0.012;
      leaf.scale = teacher.scale * (0.86 + 0.08 * wave);
      leaf.opacity = (still ? 0.8 : voice.value * wave) * smooth(0.8, 1, show);
      leaf.hidden = leaf.opacity < 0.02;
    });
  }

  return {
    puppets: [teacher, student, ...leaves],
    update(context) {
      const { frame, box } = context;
      const b = box(root);
      if (!b.near) return false;
      const { enter, leave, here } = stay(b, frame);
      show = smooth(0.25, 0.85, enter) * (1 - smooth(0.1, 0.7, leave));
      const t = box(marks.teacher);
      const s = box(marks.student);
      const foot = (m: typeof t) => m.y + m.h / 2;
      const wing = frame.width * 0.2;
      const big = t.h / TALL.guru;
      arrive(teacher, { x: t.x, y: foot(t), scale: big }, show, -wing);
      const small = s.h / TALL.siswa;
      arrive(student, { x: s.x, y: foot(s), scale: small }, show, wing);
      speech.update(frame, here > 0.55);
      voice.to(speech.speaker === "teacher" ? 1 : 0, 9, frame);
      hand.to(speech.speaker === "student" ? 1 : 0, 6, frame);
      talk(frame);
      sound(frame);
      turn.update(root, context, here, frame.narrow ? 0 : 0.38);
      return true;
    },
  };
}
