import { affine, compose, type Affine } from "../math";
import { atlasEntry, type AtlasEntry } from "./atlas";
import { bonesFor, type Bone } from "./bones";

type Settable =
  | "x"
  | "y"
  | "z"
  | "scale"
  | "flip"
  | "rotation"
  | "casts"
  | "solid"
  | "room"
  | "shade"
  | "hidden"
  | "opacity";
type PuppetInit = Partial<Pick<Puppet, Settable>>;

/**
 * One leather figure. x and y say where its shadow falls while the lamp is at
 * rest, in CSS pixels from the centre of the viewport, y down.
 */
export class Puppet {
  readonly entry: AtlasEntry;
  readonly bones: Bone[];
  x = 0;
  y = 0;
  /** Distance from the cloth as a fraction of the lamp's distance. */
  z = 0.06;
  scale = 1;
  rotation = 0;
  /** Turn around the rod, in radians. */
  yaw = 0;
  /** Tilt toward the lamp: depth gained per pixel of height. */
  lean = 0;
  flip = false;
  opacity = 1;
  hidden = false;
  /** Leaves a shadow on the cloth. Off for things that stand behind the lamp. */
  casts = true;
  /** Drawn as a painted object when the visitor is behind the screen. */
  solid = true;
  /** Stands in the room: x, y and scale are its real place, not its shadow's. */
  room = false;
  /** Brightness of the painted object. */
  shade = 1;

  constructor(
    readonly id: string,
    init: PuppetInit = {},
    /** Use only some parts of the sheet. */
    only?: string[]
  ) {
    this.entry = atlasEntry(id);
    this.bones = bonesFor(this.entry).filter(
      (b) => !only || only.includes(b.part)
    );
    if (only?.length === 1) this.bones[0].at = [0, 0];
    Object.assign(this, init);
  }

  root(): Affine {
    return affine(
      this.x,
      this.y,
      this.rotation,
      this.flip ? -this.scale : this.scale,
      this.scale
    );
  }

  bone(part: string): Bone | undefined {
    return this.bones.find((b) => b.part === part);
  }

  /** Angles in degrees, clockwise, as in the drawings. */
  turn(angles: Record<string, number>) {
    for (const [part, angle] of Object.entries(angles)) {
      const bone = this.bone(part);
      if (bone) bone.angle = (angle * Math.PI) / 180;
    }
  }

  show(...parts: string[]) {
    for (const bone of this.bones) bone.shown = parts.includes(bone.part);
  }

  /** Where every visible part sits, back to front. */
  layout(): { part: string; model: Affine }[] {
    const solved = new Map<string, Affine>();
    const root = this.root();
    const solve = (bone: Bone): Affine => {
      const known = solved.get(bone.part);
      if (known) return known;
      const parent = bone.parent && this.bone(bone.parent);
      const model = compose(
        parent ? solve(parent) : root,
        affine(bone.at[0], bone.at[1], bone.angle, bone.stretch)
      );
      solved.set(bone.part, model);
      return model;
    };
    return this.bones
      .filter((b) => b.shown)
      .map((b) => ({ part: b.part, model: solve(b) }));
  }

  /** World position of a point given in a part's own space. */
  point(part: string, x: number, y: number): [number, number] {
    const m = this.layout().find((l) => l.part === part)?.model ?? this.root();
    return [m[0] * x + m[2] * y + m[4], m[1] * x + m[3] * y + m[5]];
  }
}
