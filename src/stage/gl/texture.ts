export interface Texture {
  handle: WebGLTexture;
  width: number;
  height: number;
}

type Kind = "mask" | "colour" | "alpha";

interface Options {
  kind: Kind;
  repeat?: boolean;
}

function formats(gl: WebGL2RenderingContext, kind: Kind): [number, number] {
  if (kind === "mask") return [gl.R8, gl.RED];
  if (kind === "colour") return [gl.RGB8, gl.RGB];
  return [gl.RGBA8, gl.RGBA];
}

export function uploadTexture(
  gl: WebGL2RenderingContext,
  source: TexImageSource & { width: number; height: number },
  { kind, repeat = false }: Options
): Texture {
  const handle = gl.createTexture()!;
  const [internal, format] = formats(gl, kind);
  gl.bindTexture(gl.TEXTURE_2D, handle);
  gl.pixelStorei(gl.UNPACK_ALIGNMENT, 1);
  gl.texImage2D(
    gl.TEXTURE_2D,
    0,
    internal,
    format,
    gl.UNSIGNED_BYTE,
    source
  );
  gl.generateMipmap(gl.TEXTURE_2D);
  const wrap = repeat ? gl.REPEAT : gl.CLAMP_TO_EDGE;
  gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_S, wrap);
  gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_T, wrap);
  gl.texParameteri(
    gl.TEXTURE_2D,
    gl.TEXTURE_MIN_FILTER,
    gl.LINEAR_MIPMAP_LINEAR
  );
  gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MAG_FILTER, gl.LINEAR);
  return { handle, width: source.width, height: source.height };
}

export async function loadTexture(
  gl: WebGL2RenderingContext,
  url: string,
  options: Options
): Promise<Texture> {
  const response = await fetch(url);
  if (!response.ok) throw new Error(`${response.status} for ${url}`);
  const bitmap = await createImageBitmap(await response.blob(), {
    premultiplyAlpha: "none",
    colorSpaceConversion: "none",
  });
  const texture = uploadTexture(gl, bitmap, options);
  bitmap.close();
  return texture;
}

export function noiseTexture(gl: WebGL2RenderingContext, size = 256): Texture {
  const data = new Uint8ClampedArray(size * size * 4);
  const lattice = (cells: number) =>
    Float32Array.from({ length: cells * cells }, () => Math.random());
  const octaves = [4, 8, 16, 32, 64].map((n) => ({ n, v: lattice(n) }));
  const sample = (x: number, y: number, n: number, v: Float32Array) => {
    const gx = (x / size) * n;
    const gy = (y / size) * n;
    const ix = Math.floor(gx);
    const iy = Math.floor(gy);
    const fx = (gx - ix) ** 2 * (3 - 2 * (gx - ix));
    const fy = (gy - iy) ** 2 * (3 - 2 * (gy - iy));
    const at = (a: number, b: number) => v[(b % n) * n + (a % n)];
    const top = at(ix, iy) * (1 - fx) + at(ix + 1, iy) * fx;
    const low = at(ix, iy + 1) * (1 - fx) + at(ix + 1, iy + 1) * fx;
    return top * (1 - fy) + low * fy;
  };
  for (let y = 0; y < size; y++) {
    for (let x = 0; x < size; x++) {
      const o = octaves.map(({ n, v }) => sample(x, y, n, v));
      const i = (y * size + x) * 4;
      data[i] = (o[0] * 0.5 + o[1] * 0.3 + o[2] * 0.2) * 255;
      data[i + 1] = (o[1] * 0.4 + o[2] * 0.35 + o[3] * 0.25) * 255;
      data[i + 2] = (o[3] * 0.5 + o[4] * 0.5) * 255;
      data[i + 3] = Math.random() * 255;
    }
  }
  return uploadTexture(gl, new ImageData(data, size, size), {
    kind: "alpha",
    repeat: true,
  });
}
