import { createTarget, type Target } from "./gl/target";
import type { Lamp } from "./lamp";
import type { MoodMixer } from "./moods";
import { ClothPass } from "./passes/cloth";
import { FloorPass } from "./passes/floor";
import { LeatherPass } from "./passes/leather";
import { ObjectsPass } from "./passes/objects";
import type { Library } from "./puppets/library";
import type { Puppet } from "./puppets/puppet";
import type { Backdrop, Dye, Frame, Spot, View } from "./types";

export interface Picture {
  frame: Frame;
  view: View;
  lamp: Lamp;
  mood: MoodMixer;
  dye: Dye;
  spot: Spot;
  ripples: Float32Array;
  reads: Float32Array;
  lift: number;
  backdrop: Backdrop | null;
  puppets: Puppet[];
  density: number;
}

type Locate = (name: string) => WebGLUniformLocation | null;

/** Seen straight from the front the room is hidden, so nothing there is drawn. */
export const isOpen = ({ theta, reach }: View) =>
  Math.abs(Math.sin(theta)) > 0.002 || Math.cos(theta) < 0 || reach !== 1;

/** Where the floor lies, below the foot of the cloth. */
export const floorLevel = ({ height, unit }: Frame) =>
  height * 0.5 + unit * 0.075;

export class Renderer {
  readonly leather: LeatherPass;
  readonly cloth: ClothPass;
  readonly shadow: Target;
  private floor: FloorPass;
  private objects: ObjectsPass;
  private quad: WebGLVertexArrayObject;

  constructor(
    readonly gl: WebGL2RenderingContext,
    readonly library: Library
  ) {
    const corners = new Float32Array([0, 0, 1, 0, 0, 1, 1, 1]);
    gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer());
    gl.bufferData(gl.ARRAY_BUFFER, corners, gl.STATIC_DRAW);
    this.quad = gl.createVertexArray()!;
    gl.bindVertexArray(this.quad);
    gl.enableVertexAttribArray(0);
    gl.vertexAttribPointer(0, 2, gl.FLOAT, false, 0, 0);
    this.leather = new LeatherPass(gl, library);
    this.cloth = new ClothPass(gl);
    this.floor = new FloorPass(gl);
    this.objects = new ObjectsPass(this);
    this.shadow = createTarget(gl);
    gl.disable(gl.DEPTH_TEST);
  }

  render(pic: Picture) {
    const { gl } = this;
    const cos = Math.cos(pic.view.theta);
    const open = isOpen(pic.view);
    gl.bindVertexArray(this.quad);
    gl.enable(gl.BLEND);
    this.castShadows(pic, open);

    gl.bindFramebuffer(gl.FRAMEBUFFER, null);
    gl.viewport(0, 0, gl.drawingBufferWidth, gl.drawingBufferHeight);
    gl.clearColor(0.078, 0.031, 0.02, 1);
    gl.clear(gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT);
    if (pic.backdrop) {
      pic.backdrop(gl.drawingBufferWidth, gl.drawingBufferHeight);
      gl.bindVertexArray(this.quad);
      if (Math.abs(pic.lift) < pic.frame.height) this.sheet(pic, open);
      return;
    }
    if (open) this.ground(pic);
    if (cos >= 0 && open) this.objects.draw(pic, cos);
    this.sheet(pic, open);
    if (cos < 0) this.objects.draw(pic, cos);
  }

  /** Sends the camera to whichever program is in use. */
  camera(at: Locate, { frame, view, lamp }: Picture) {
    const { gl } = this;
    const [c, s] = [Math.cos(view.theta), Math.sin(view.theta)];
    gl.uniform4f(at("u_camA"), c, s, lamp.z * 1.9, view.reach);
    const [sx, sy] = [2 / frame.width, 2 / frame.height];
    gl.uniform4f(at("u_camB"), sx, sy, view.panX, view.panY);
  }

  private castShadows({ lamp, frame, puppets }: Picture, painted: boolean) {
    const { gl } = this;
    this.shadow.bind();
    gl.clearColor(1, 1, 1, 1);
    gl.clear(gl.COLOR_BUFFER_BIT);
    gl.blendFunc(gl.DST_COLOR, gl.ZERO);
    const cast = this.leather.program("shadow");
    cast.use();
    gl.uniform3f(cast.at("u_lamp"), lamp.x, lamp.y, lamp.z);
    gl.uniform2f(cast.at("u_half"), frame.width / 2, frame.height / 2);
    const casters = puppets.filter((p) => p.casts);
    this.leather.draw("shadow", casters, lamp, painted);
  }

  private ground(pic: Picture) {
    const { gl } = this;
    const { frame, lamp } = pic;
    gl.disable(gl.BLEND);
    this.floor.program.use();
    this.camera(this.floor.program.at, pic);
    const noise = this.cloth.noise.handle;
    this.floor.draw(noise, lamp, frame.width, floorLevel(frame));
    gl.enable(gl.BLEND);
  }

  private sheet(pic: Picture, open: boolean) {
    const { gl } = this;
    const { frame, spot, dye, ripples, reads, lift, density } = pic;
    gl.disable(gl.BLEND);
    const { program } = this.cloth;
    program.use();
    this.camera(program.at, pic);
    const thin = Math.max(5, Math.min(12, frame.unit * 0.011));
    this.cloth.draw(
      {
        half: [frame.width / 2, frame.height / 2],
        ramp: pic.mood.ramp,
        hem: [thin, open ? thin : -4],
        time: frame.time,
        shadow: this.shadow.texture,
        ...{ spot, dye, ripples, reads, lift, density },
      },
      pic.lamp
    );
    gl.enable(gl.BLEND);
  }
}
