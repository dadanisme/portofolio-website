import { createTarget, type Target } from "./gl/target";
import type { Lamp } from "./lamp";
import type { MoodMixer } from "./moods";
import { ClothPass } from "./passes/cloth";
import { GlowPass } from "./passes/glow";
import { LeatherPass } from "./passes/leather";
import type { Library } from "./puppets/library";
import type { Puppet } from "./puppets/puppet";
import type { Dye, Frame, View } from "./types";

export interface Picture {
  frame: Frame;
  view: View;
  lamp: Lamp;
  mood: MoodMixer;
  dye: Dye;
  spot: { x: number; y: number; radius: number; strength: number };
  ripples: Float32Array;
  lift: number;
  puppets: Puppet[];
  density: number;
}

/** Extra drawing a scene can add around the cloth (3D models, sprites). */
export type Extra = (
  renderer: Renderer,
  picture: Picture,
  when: "shadow" | "back" | "front"
) => void;

export class Renderer {
  readonly leather: LeatherPass;
  readonly cloth: ClothPass;
  readonly glow: GlowPass;
  readonly shadow: Target;
  extras = new Set<Extra>();

  constructor(
    readonly gl: WebGL2RenderingContext,
    readonly library: Library
  ) {
    const quad = gl.createBuffer();
    gl.bindBuffer(gl.ARRAY_BUFFER, quad);
    const corners = new Float32Array([0, 0, 1, 0, 0, 1, 1, 1]);
    gl.bufferData(gl.ARRAY_BUFFER, corners, gl.STATIC_DRAW);
    this.quad = gl.createVertexArray()!;
    gl.bindVertexArray(this.quad);
    gl.enableVertexAttribArray(0);
    gl.vertexAttribPointer(0, 2, gl.FLOAT, false, 0, 0);
    this.leather = new LeatherPass(gl, library);
    this.cloth = new ClothPass(gl);
    this.glow = new GlowPass(gl);
    this.shadow = createTarget(gl);
    gl.disable(gl.DEPTH_TEST);
  }

  readonly quad: WebGLVertexArrayObject;

  /** Sends the camera to whichever program is in use. */
  camera(at: (name: string) => WebGLUniformLocation | null, pic: Picture) {
    const { gl } = this;
    const { frame, view, lamp } = pic;
    const focal = lamp.z * 1.9;
    const [c, s] = [Math.cos(view.theta), Math.sin(view.theta)];
    gl.uniform4f(at("u_camA"), c, s, focal, view.reach);
    gl.uniform4f(
      at("u_camB"),
      2 / frame.width,
      2 / frame.height,
      view.panX,
      view.panY
    );
  }

  render(pic: Picture) {
    const { gl } = this;
    const { frame, lamp, view } = pic;
    const half: [number, number] = [frame.width / 2, frame.height / 2];
    gl.bindVertexArray(this.quad);
    gl.enable(gl.BLEND);

    this.shadow.bind();
    gl.clearColor(1, 1, 1, 1);
    gl.clear(gl.COLOR_BUFFER_BIT);
    gl.blendFunc(gl.DST_COLOR, gl.ZERO);
    const cast = this.leather.program("shadow");
    cast.use();
    gl.uniform3f(cast.at("u_lamp"), lamp.x, lamp.y, lamp.z);
    gl.uniform2f(cast.at("u_half"), ...half);
    const behind = Math.cos(view.theta) < 0;
    const stained = behind || Math.abs(Math.sin(view.theta)) > 0.02;
    const casters = pic.puppets.filter((p) => p.casts);
    this.leather.draw("shadow", casters, lamp, stained);
    this.extras.forEach((draw) => draw(this, pic, "shadow"));

    gl.bindFramebuffer(gl.FRAMEBUFFER, null);
    gl.viewport(0, 0, gl.drawingBufferWidth, gl.drawingBufferHeight);
    gl.clearColor(0.078, 0.031, 0.02, 1);
    gl.clear(gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT);
    const open = stained || pic.lift > 0 || view.reach !== 1;
    if (!behind && open) this.objects(pic);
    this.sheet(pic, half);
    if (behind) this.objects(pic);
    this.extras.forEach((draw) => draw(this, pic, "front"));
  }

  private sheet(pic: Picture, half: [number, number]) {
    const { gl } = this;
    gl.bindVertexArray(this.quad);
    gl.disable(gl.BLEND);
    const { program } = this.cloth;
    program.use();
    this.camera(program.at, pic);
    const { mood, dye, spot, ripples, lift, density, frame, lamp } = pic;
    const thin = Math.max(5, Math.min(12, frame.unit * 0.011));
    this.cloth.draw(
      {
        half,
        ramp: mood.ramp,
        dye,
        spot,
        ripples,
        hem: [thin, Math.sin(pic.view.theta) || pic.view.reach !== 1 ? thin : -4],
        lift,
        time: frame.time,
        density,
        shadow: this.shadow.texture,
      },
      lamp
    );
    gl.enable(gl.BLEND);
  }

  private objects(pic: Picture) {
    const { gl } = this;
    const { lamp, frame } = pic;
    this.extras.forEach((draw) => draw(this, pic, "back"));
    gl.bindVertexArray(this.quad);
    gl.blendFunc(gl.ONE, gl.ONE_MINUS_SRC_ALPHA);
    const paint = this.leather.program("paint");
    paint.use();
    this.camera(paint.at, pic);
    gl.uniform3f(paint.at("u_lamp"), lamp.x, lamp.y, lamp.z);
    gl.uniform1f(paint.at("u_power"), lamp.power);
    const solid = pic.puppets.filter((p) => p.solid);
    this.leather.draw("paint", solid, lamp, true);

    gl.blendFunc(gl.ONE, gl.ONE);
    const { program } = this.glow;
    program.use();
    this.camera(program.at, pic);
    this.glow.begin(this.cloth.noise.handle, frame.time);
    const at: [number, number, number] = [lamp.x, lamp.y, lamp.z];
    const u = frame.unit;
    this.glow.sprite(0, at, [u * 0.5, u * 0.5], [0.5, 0.2, 0.05, lamp.power]);
    this.glow.sprite(1, at, [u * 0.03, u * 0.075], [1, 1, 1, 1]);
    gl.blendFunc(gl.ONE, gl.ONE_MINUS_SRC_ALPHA);
  }
}
