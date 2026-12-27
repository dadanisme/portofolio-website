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
    const ordered =
      layer === "paint" ? [...puppets].sort((a, b) => a.z - b.z) : puppets;
    for (const puppet of ordered) {
      if (puppet.hidden || puppet.opacity < 0.01) continue;
      const sheet = this.library.want(puppet.id, painted || layer === "paint");
      if (!sheet.mask || (layer === "paint" && !sheet.paint)) continue;
      gl.activeTexture(gl.TEXTURE1);
      gl.bindTexture(gl.TEXTURE_2D, (sheet.paint ?? sheet.mask).handle);
      gl.activeTexture(gl.TEXTURE0);
      gl.bindTexture(gl.TEXTURE_2D, sheet.mask.handle);
      if (layer === "shadow")
        gl.uniform1f(program.at("u_stain"), sheet.paint ? 1 : 0);
      this.drawParts(program, layer, puppet, lamp);
    }
  }

  private drawParts(p: Program, layer: Layer, puppet: Puppet, lamp: Lamp) {
    const { gl } = this;
    const { entry } = puppet;
    const shrink = 1 - puppet.z;
    const toBody: Affine = affine(
      lamp.restX * puppet.z,
      lamp.restY * puppet.z,
      0,
      shrink
    );
    const z = puppet.z * lamp.z;
    const rod = puppet.x * shrink + lamp.restX * puppet.z;
    const base = puppet.y * shrink + lamp.restY * puppet.z;
    gl.uniform4f(
      p.at("u_pose"),
      z,
      Math.cos(puppet.yaw),
      Math.sin(puppet.yaw),
      rod
    );
    gl.uniform2f(p.at("u_lean"), base, puppet.lean);
    if (layer === "shadow") {
      const texels = entry.s / Math.max(puppet.scale, 0.01);
      gl.uniform4f(p.at("u_soft"), texels, lamp.radius, lamp.z, 0.45);
      gl.uniform4f(p.at("u_tint"), 0.075, 0.022, 0.01, puppet.opacity);
    } else gl.uniform2f(p.at("u_look"), puppet.opacity, 1);

    puppet.layout().forEach(({ part, model }, i) => {
      const m = compose(toBody, model);
      const { r, o } = entry.parts[part];
      gl.uniform4f(
        p.at("u_uv"),
        r[0] / entry.w,
        r[1] / entry.h,
        r[2] / entry.w,
        r[3] / entry.h
      );
      gl.uniform4f(
        p.at("u_box"),
        o[0],
        o[1],
        r[2] / entry.s,
        r[3] / entry.s
      );
      gl.uniformMatrix3fv(p.at("u_model"), false, [
        m[0],
        m[1],
        0,
        m[2],
        m[3],
        0,
        m[4],
        m[5],
        1,
      ]);
      if (i) gl.uniform4f(
          p.at("u_pose"),
          z + i * 1.2,
          Math.cos(puppet.yaw),
          Math.sin(puppet.yaw),
          rod
        );
      gl.drawArrays(gl.TRIANGLE_STRIP, 0, 4);
    });
  }
}
