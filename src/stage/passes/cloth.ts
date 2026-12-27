import { createProgram, type Program } from "../gl/program";
import { loadTexture, noiseTexture, type Texture } from "../gl/texture";
import type { Lamp } from "../lamp";
import { clothFrag, clothVert } from "../shaders/cloth";
import type { Dye } from "../types";

export interface ClothState {
  half: [number, number];
  ramp: Float32Array;
  dye: Dye;
  spot: { x: number; y: number; radius: number; strength: number };
  ripples: Float32Array;
  hem: [number, number];
  lift: number;
  time: number;
  density: number;
  shadow: WebGLTexture;
}

export class ClothPass {
  readonly program: Program;
  readonly noise: Texture;
  private batik?: Texture;
  private asked = false;

  constructor(private gl: WebGL2RenderingContext) {
    this.program = createProgram(gl, clothVert, clothFrag);
    this.noise = noiseTexture(gl);
  }

  private wantBatik() {
    if (this.asked) return;
    this.asked = true;
    loadTexture(this.gl, "/puppets/batik.webp", {
      kind: "colour",
      repeat: true,
    })
      .then((t) => (this.batik = t))
      .catch(() => window.setTimeout(() => (this.asked = false), 4000));
  }

  draw(state: ClothState, lamp: Lamp) {
    const { gl, program: p } = this;
    const [hx, hy] = state.half;
    if (state.dye.amount > 0 || state.dye.radius > 0) this.wantBatik();
    gl.uniform1i(p.at("u_shadow"), 0);
    gl.uniform1i(p.at("u_noise"), 1);
    gl.uniform1i(p.at("u_batik"), 2);
    const bound = [state.shadow, this.noise.handle, this.batik?.handle ?? null];
    bound.forEach((texture, i) => {
      gl.activeTexture(gl.TEXTURE0 + i);
      gl.bindTexture(gl.TEXTURE_2D, texture ?? this.noise.handle);
    });
    gl.uniform4f(p.at("u_rect"), -hx, -hy, hx * 2, hy * 2);
    gl.uniform2f(p.at("u_half"), hx, hy);
    gl.uniform3fv(p.at("u_ramp"), state.ramp);
    const { dye, spot } = state;
    gl.uniform4f(
      p.at("u_dye"),
      dye.x,
      dye.y,
      dye.radius,
      this.batik ? dye.amount : 0
    );
    gl.uniform4fv(p.at("u_ripple"), state.ripples);
    gl.uniform4f(p.at("u_spot"), spot.x, spot.y, spot.radius, spot.strength);
    gl.uniform2f(p.at("u_hem"), state.hem[0], state.hem[1]);
    gl.uniform1f(p.at("u_lift"), state.lift);
    gl.uniform1f(p.at("u_time"), state.time);
    gl.uniform1f(p.at("u_px"), state.density);
    gl.uniform3f(p.at("u_lamp"), lamp.x, lamp.y, lamp.z);
    gl.uniform1f(p.at("u_power"), lamp.power);
    gl.drawArrays(gl.TRIANGLE_STRIP, 0, 4);
  }

  dispose() {
    this.gl.deleteTexture(this.noise.handle);
    if (this.batik) this.gl.deleteTexture(this.batik.handle);
  }
}
