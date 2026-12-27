import { createProgram, type Program } from "../gl/program";
import { orbit, type KingdomView } from "./camera";
import { attachCorners, uploadKingdom, type KingdomMesh } from "./upload";
import { decodeKingdom, type KingdomModel } from "./decode";
import { SUN, VOXEL_FRAG, VOXEL_VERT } from "./shaders";
import { SKY_FRAG, SKY_VERT } from "./sky";

/** sea level in voxels above the lowest layer */
const SEA = 0.45;

export type { KingdomView };

export class KingdomPass {
  private readonly sky: Program;
  private readonly voxels: Program;
  private readonly corners: WebGLBuffer;
  private readonly plane: WebGLVertexArrayObject;
  private mesh: KingdomMesh | null = null;
  private model: KingdomModel | null = null;
  private gone = false;

  constructor(private readonly gl: WebGL2RenderingContext) {
    this.sky = createProgram(gl, SKY_VERT, SKY_FRAG, ["a_corner"]);
    this.voxels = createProgram(gl, VOXEL_VERT, VOXEL_FRAG, [
      "a_corner",
      "a_cell",
      "a_quad",
      "a_ao",
    ]);
    this.corners = gl.createBuffer()!;
    this.plane = gl.createVertexArray()!;
    gl.bindVertexArray(this.plane);
    attachCorners(gl, this.corners);
    gl.bindVertexArray(null);
  }

  get ready() {
    return this.model !== null;
  }

  get bounds() {
    return { radius: this.model?.radius ?? 0, height: this.model?.height ?? 0 };
  }

  async load(url: string) {
    const response = await fetch(url);
    if (!response.ok || !response.body)
      throw new Error(`Kingdom model: ${response.status}`);
    const plain = response.body.pipeThrough(new DecompressionStream("gzip"));
    const model = decodeKingdom(await new Response(plain).arrayBuffer());
    if (this.gone) return;
    this.release();
    this.mesh = uploadKingdom(this.gl, model, this.corners);
    this.model = model;
  }

  draw(o: KingdomView) {
    const { gl, model } = this;
    if (!model || !this.sky.ready() || !this.voxels.ready()) return;
    const camera = orbit(o, model.radius * 1.6 + model.height);
    const { eye, right, up, fwd, lens, horizon } = camera;
    const level = SEA * model.voxel;

    gl.viewport(0, 0, o.width, o.height);
    gl.disable(gl.DEPTH_TEST);
    gl.disable(gl.CULL_FACE);
    gl.disable(gl.BLEND);
    this.sky.use();
    const sky = this.sky.at;
    this.shared(sky, o, eye, level);
    gl.uniform3fv(sky("u_right"), right);
    gl.uniform3fv(sky("u_up"), up);
    gl.uniform3fv(sky("u_fwd"), fwd);
    gl.uniform4f(sky("u_lens"), lens[0], lens[1], o.shiftX, o.shiftY);
    gl.uniform1f(sky("u_horizon"), horizon);
    gl.uniform1f(sky("u_half"), model.half);
    gl.uniform1f(sky("u_time"), o.time);
    gl.uniform1i(sky("u_coast"), 0);
    gl.activeTexture(gl.TEXTURE0);
    gl.bindTexture(gl.TEXTURE_2D, this.mesh!.coast);
    gl.bindVertexArray(this.plane);
    gl.drawArrays(gl.TRIANGLE_STRIP, 0, 4);

    gl.enable(gl.DEPTH_TEST);
    gl.depthMask(true);
    gl.clear(gl.DEPTH_BUFFER_BIT);
    this.voxels.use();
    const at = this.voxels.at;
    this.shared(at, o, eye, level);
    gl.uniformMatrix4fv(at("u_clip"), false, camera.clip);
    gl.uniform3fv(at("u_origin"), model.origin);
    gl.uniform1i(at("u_palette"), 0);
    gl.bindTexture(gl.TEXTURE_2D, this.mesh!.palette);
    gl.bindVertexArray(this.mesh!.vao);
    gl.drawArraysInstanced(gl.TRIANGLE_STRIP, 0, 4, model.count);

    gl.bindVertexArray(null);
    gl.disable(gl.DEPTH_TEST);
    gl.enable(gl.BLEND);
    gl.blendFunc(gl.ONE, gl.ONE_MINUS_SRC_ALPHA);
  }

  private shared(
    at: Program["at"],
    o: KingdomView,
    eye: number[],
    level: number
  ) {
    const { gl } = this;
    gl.uniform3fv(at("u_eye"), eye);
    gl.uniform3fv(at("u_sun"), this.sun);
    gl.uniform1f(at("u_dawn"), o.dawn);
    gl.uniform1f(at("u_level"), level);
    gl.uniform1f(at("u_voxel"), this.model!.voxel);
    // haze starts no closer than the far island, so close views stay clear
    gl.uniform1f(at("u_far"), Math.max(o.distance, this.model!.radius * 2.6));
  }

  private readonly sun = SUN.map((v) => v / Math.hypot(...SUN));

  private release() {
    this.mesh?.dispose();
    this.mesh = null;
    this.model = null;
  }

  dispose() {
    this.gone = true;
    this.release();
    this.gl.deleteVertexArray(this.plane);
    this.gl.deleteBuffer(this.corners);
    this.gl.deleteProgram(this.sky.handle);
    this.gl.deleteProgram(this.voxels.handle);
  }
}
