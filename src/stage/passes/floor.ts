import { createProgram, type Program } from "../gl/program";
import type { Lamp } from "../lamp";
import { floorFrag, floorVert } from "../shaders/floor";

/** The ground of the room, from the audience side to behind the player. */
export class FloorPass {
  readonly program: Program;

  constructor(private gl: WebGL2RenderingContext) {
    this.program = createProgram(gl, floorVert, floorFrag);
  }

  draw(noise: WebGLTexture, lamp: Lamp, width: number, level: number) {
    const { gl, program: p } = this;
    gl.activeTexture(gl.TEXTURE0);
    gl.bindTexture(gl.TEXTURE_2D, noise);
    gl.uniform1i(p.at("u_noise"), 0);
    const reach = lamp.z * 2.3;
    const wide = Math.max(width * 1.5, lamp.z * 1.9);
    gl.uniform4f(p.at("u_area"), -wide, -reach * 0.72, wide * 2, reach * 1.72);
    gl.uniform3f(p.at("u_lamp"), lamp.x, lamp.y, lamp.z);
    gl.uniform1f(p.at("u_power"), lamp.power);
    gl.uniform1f(p.at("u_level"), level);
    gl.uniform1f(p.at("u_step"), lamp.z * 0.022);
    gl.drawArrays(gl.TRIANGLE_STRIP, 0, 4);
  }
}
