import { createProgram, type Program } from "../gl/program";
import { glowFrag, glowVert } from "../shaders/glow";

export type GlowKind = 0 | 1 | 2;

export class GlowPass {
  readonly program: Program;

  constructor(private gl: WebGL2RenderingContext) {
    this.program = createProgram(gl, glowVert, glowFrag);
  }

  begin(noise: WebGLTexture, time: number) {
    const { gl, program: p } = this;
    gl.activeTexture(gl.TEXTURE0);
    gl.bindTexture(gl.TEXTURE_2D, noise);
    gl.uniform1i(p.at("u_noise"), 0);
    gl.uniform1f(p.at("u_time"), time);
  }

  sprite(
    kind: GlowKind,
    at: [number, number, number],
    size: [number, number],
    colour: [number, number, number, number]
  ) {
    const { gl, program: p } = this;
    gl.uniform1f(p.at("u_kind"), kind);
    gl.uniform3f(p.at("u_at"), ...at);
    gl.uniform2f(p.at("u_size"), ...size);
    gl.uniform4f(p.at("u_colour"), ...colour);
    gl.drawArrays(gl.TRIANGLE_STRIP, 0, 4);
  }
}
