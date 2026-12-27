import type { KingdomModel } from "./decode";

export interface KingdomMesh {
  vao: WebGLVertexArrayObject;
  palette: WebGLTexture;
  coast: WebGLTexture;
  dispose(): void;
}

function texture(
  gl: WebGL2RenderingContext,
  internal: number,
  format: number,
  size: [number, number],
  data: Uint8Array,
  filter: number
) {
  const handle = gl.createTexture()!;
  gl.activeTexture(gl.TEXTURE0);
  gl.bindTexture(gl.TEXTURE_2D, handle);
  gl.pixelStorei(gl.UNPACK_ALIGNMENT, 1);
  gl.pixelStorei(gl.UNPACK_FLIP_Y_WEBGL, false);
  gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL, false);
  gl.texImage2D(
    gl.TEXTURE_2D,
    0,
    internal,
    ...size,
    0,
    format,
    gl.UNSIGNED_BYTE,
    data
  );
  gl.pixelStorei(gl.UNPACK_ALIGNMENT, 4);
  gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, filter);
  gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MAG_FILTER, filter);
  gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE);
  gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE);
  return handle;
}

/**
 * The four corners of a quad as attribute 0, once per vertex. Without that
 * slot some desktop drivers copy every buffer before they draw.
 */
export function attachCorners(gl: WebGL2RenderingContext, buffer: WebGLBuffer) {
  gl.bindBuffer(gl.ARRAY_BUFFER, buffer);
  const corners = new Int8Array([0, 0, 1, 0, 0, 1, 1, 1]);
  gl.bufferData(gl.ARRAY_BUFFER, corners, gl.STATIC_DRAW);
  gl.enableVertexAttribArray(0);
  gl.vertexAttribIPointer(0, 2, gl.BYTE, 2, 0);
}

/** One instance per quad plus the palette and the sea map. */
export function uploadKingdom(
  gl: WebGL2RenderingContext,
  model: KingdomModel,
  corners: WebGLBuffer
): KingdomMesh {
  const vao = gl.createVertexArray()!;
  const buffer = gl.createBuffer()!;
  gl.bindVertexArray(vao);
  attachCorners(gl, corners);
  gl.bindBuffer(gl.ARRAY_BUFFER, buffer);
  gl.bufferData(gl.ARRAY_BUFFER, model.quads, gl.STATIC_DRAW);
  const attribute = (i: number, size: number, type: number, offset: number) => {
    gl.enableVertexAttribArray(i);
    gl.vertexAttribIPointer(i, size, type, 12, offset);
    gl.vertexAttribDivisor(i, 1);
  };
  attribute(1, 3, gl.SHORT, 0);
  attribute(2, 4, gl.UNSIGNED_BYTE, 6);
  attribute(3, 1, gl.UNSIGNED_BYTE, 10);
  gl.bindVertexArray(null);

  const colours: [number, number] = [model.palette.length / 4, 1];
  const side: [number, number] = [model.mapSize, model.mapSize];
  const palette = texture(
    gl,
    gl.RGBA8,
    gl.RGBA,
    colours,
    model.palette,
    gl.NEAREST
  );
  const coast = texture(gl, gl.RG8, gl.RG, side, model.sea, gl.LINEAR);

  return {
    vao,
    palette,
    coast,
    dispose() {
      gl.deleteVertexArray(vao);
      gl.deleteBuffer(buffer);
      gl.deleteTexture(palette);
      gl.deleteTexture(coast);
    },
  };
}
