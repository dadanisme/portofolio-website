import type { Puppet } from "../puppets/puppet";
import type { Picture, Renderer } from "../renderer";
import { GlowPass } from "./glow";

type Point = [number, number, number];

/** Painted leather and the flame in the room behind the cloth, far to near. */
export class ObjectsPass {
  private glow: GlowPass;

  constructor(private renderer: Renderer) {
    this.glow = new GlowPass(renderer.gl);
  }

  draw(pic: Picture, cos: number) {
    const near = (p: Puppet) => (cos < 0 ? p.z >= 0.98 : p.z < 0.98);
    const solid = pic.puppets
      .filter((p) => p.solid)
      .sort((a, b) => (cos < 0 ? a.z - b.z : b.z - a.z));
    const [front, back] = [solid.filter(near), solid.filter((p) => !near(p))];
    this.painted(pic, back);
    this.flame(pic);
    this.painted(pic, front);
  }

  private painted(pic: Picture, puppets: Puppet[]) {
    const { gl, leather } = this.renderer;
    const { lamp } = pic;
    gl.blendFunc(gl.ONE, gl.ONE_MINUS_SRC_ALPHA);
    const paint = leather.program("paint");
    paint.use();
    this.renderer.camera(paint.at, pic);
    gl.uniform3f(paint.at("u_lamp"), lamp.x, lamp.y, lamp.z);
    gl.uniform1f(paint.at("u_power"), lamp.power);
    leather.draw("paint", puppets, lamp, true);
  }

  private flame(pic: Picture) {
    const { gl, cloth } = this.renderer;
    const { lamp, frame } = pic;
    const { program } = this.glow;
    gl.blendFunc(gl.ONE, gl.ONE);
    program.use();
    this.renderer.camera(program.at, pic);
    this.glow.begin(cloth.noise.handle, frame.time);
    const u = frame.unit * lamp.power;
    const heart: Point = [lamp.x, lamp.y, lamp.z];
    this.glow.sprite(0, heart, [u * 0.42, u * 0.42], [0.5, 0.2, 0.05, 0.85]);
    const tip: Point = [lamp.x, lamp.y - u * 0.03, lamp.z];
    this.glow.sprite(1, tip, [u * 0.026, u * 0.06], [1, 1, 1, 1]);
    gl.blendFunc(gl.ONE, gl.ONE_MINUS_SRC_ALPHA);
  }
}
