import type { Lamp } from "./lamp";
import { wobble } from "./math";
import { reach } from "./puppets/bones";
import { Puppet } from "./puppets/puppet";
import { floorLevel } from "./renderer";
import type { Frame } from "./types";

const ROOM = { room: true, casts: false } as const;

/** What always stands behind the cloth: the trunk, the lamp and the dalang. */
export class Furniture {
  readonly dalang = new Puppet("dalang", { ...ROOM, z: 1.3, shade: 0.62 });
  readonly lampBody = new Puppet("blencong", { ...ROOM, z: 1.002 });
  private trunk = new Puppet("debog", { ...ROOM, z: 0.015, shade: 0.8 });
  private cord = new Puppet("nama", { ...ROOM, z: 1.001, shade: 0.5 }, ["rod"]);
  readonly puppets = [this.trunk, this.cord, this.lampBody, this.dalang];

  update(frame: Frame, lamp: Lamp) {
    const { width, height, unit, time, still } = frame;
    const { trunk, lampBody, cord, dalang } = this;
    trunk.scale = Math.max((width * 1.05) / 2000, unit * 0.00078);
    trunk.y = height / 2 - unit * 0.008;

    const [fx, fy] = lampBody.entry.j.flame;
    lampBody.scale = unit * 0.00036;
    lampBody.x = lamp.x - fx * lampBody.scale;
    lampBody.y = lamp.y - fy * lampBody.scale;
    cord.scale = unit * 0.0012;
    cord.x = lampBody.x;
    cord.y = lampBody.y - 760 * lampBody.scale - 740 * cord.scale;

    dalang.scale = (unit * 0.5) / 962;
    dalang.x = 0;
    dalang.y = floorLevel(frame);
    dalang.flip = true;
    const s = dalang.scale;
    const beat = (seed: number) => (still ? 0 : wobble(time * 1.3, seed));
    const top = dalang.y - 760 * s;
    reach(dalang, "L", (470 + beat(2) * 60) * s, top + beat(5) * 90 * s, 1);
    reach(dalang, "R", (-470 + beat(7) * 60) * s, top + beat(9) * 90 * s, -1);
  }
}
