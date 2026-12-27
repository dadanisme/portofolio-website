import { createProgram, type Program } from "../gl/program";
import type { Lamp } from "../lamp";
import { affine, compose, type Affine } from "../math";
import type { Library } from "../puppets/library";
import type { Puppet } from "../puppets/puppet";
import {
  paintFrag,
  paintVert,
  shadowFrag,
  shadowVert,
} from "../shaders/puppet";

type Layer = "shadow" | "paint";

const HERE: Affine = [1, 0, 0, 1, 0, 0];
/** Blur that is left even when leather touches the cloth, in CSS pixels. */
const CONTACT = 0.3;

/** Draws leather either as shadow on the cloth or as the painted object. */
export class LeatherPass {
  private shadow: Program;
  private paint: Program;

  constructor(
    private gl: WebGL2RenderingContext,
    private library: Library
  ) {
    this.shadow = createProgram(gl, shadowVert, shadowFrag);
    this.paint = createProgram(gl, paintVert, paintFrag);
  }

  program(layer: Layer) {
    return layer === "shadow" ? this.shadow : this.paint;
  }

  draw(layer: Layer, puppets: Puppet[], lamp: Lamp, painted: boolean) {
    const { gl } = this;
    const program = this.program(layer);
    gl.uniform1i(program.at("u_mask"), 0);
    gl.uniform1i(program.at("u_paint"), 1);
    for (const puppet of puppets) {
      if (puppet.hidden || puppet.opacity < 0.01) continue;
      const sheet = this.library.want(puppet.id, painted || layer === "paint");
      if (!sheet.mask || (layer === "paint" && !sheet.paint)) continue;
      gl.activeTexture(gl.TEXTURE1);
      gl.bindTexture(gl.TEXTURE_2D, (sheet.paint ?? sheet.mask).handle);
      gl.activeTexture(gl.TEXTURE0);
      gl.bindTexture(gl.TEXTURE_2D, sheet.mask.handle);
      if (layer === "shadow")
        gl.uniform1f(program.at("u_stain"), painted && sheet.paint ? 1 : 0);
      this.drawParts(program, layer, puppet, lamp);
    }
  }

  private place(puppet: Puppet, lamp: Lamp): Affine {
    if (puppet.room) return HERE;
    const { z } = puppet;
    return affine(lamp.restX * z, lamp.restY * z, 0, 1 - z);
  }

  private drawParts(p: Program, layer: Layer, puppet: Puppet, lamp: Lamp) {
    const { gl } = this;
    const { entry } = puppet;
    const toBody = this.place(puppet, lamp);
    const z = puppet.z * lamp.z;
    const rod = puppet.x * toBody[0] + toBody[4];
    const base = puppet.y * toBody[3] + toBody[5];
    const cos = Math.cos(puppet.yaw);
    const sin = Math.sin(puppet.yaw);
    gl.uniform2f(p.at("u_lean"), base, puppet.lean);
    if (layer === "shadow") {
      const texels = entry.s / Math.max(puppet.scale, 0.01);
      gl.uniform4f(p.at("u_soft"), texels, lamp.radius, lamp.z, CONTACT);
      gl.uniform4f(p.at("u_tint"), 0.075, 0.022, 0.01, puppet.opacity);
    } else gl.uniform2f(p.at("u_look"), puppet.opacity, puppet.shade);

    puppet.layout().forEach(({ part, model }, i) => {
      const m = compose(toBody, model);
      const { r, o } = entry.parts[part];
      const { w, h, s } = entry;
      gl.uniform4f(p.at("u_uv"), r[0] / w, r[1] / h, r[2] / w, r[3] / h);
      gl.uniform4f(p.at("u_box"), o[0], o[1], r[2] / s, r[3] / s);
      const matrix = [m[0], m[1], 0, m[2], m[3], 0, m[4], m[5], 1];
      gl.uniformMatrix3fv(p.at("u_model"), false, matrix);
      gl.uniform4f(p.at("u_pose"), z + i * 1.2, cos, sin, rod);
      gl.drawArrays(gl.TRIANGLE_STRIP, 0, 4);
    });
  }
}
