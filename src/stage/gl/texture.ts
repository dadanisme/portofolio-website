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
  gl.texImage2D(gl.TEXTURE_2D, 0, internal, format, gl.UNSIGNED_BYTE, source);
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
