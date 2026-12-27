import { uploadTexture, type Texture } from "./texture";

/** Smooth noise that repeats, from `cells` random values along each side. */
function octave(size: number, cells: number) {
  const value = Float32Array.from({ length: cells * cells }, Math.random);
  const from = new Uint16Array(size);
  const to = new Uint16Array(size);
  const ease = new Float32Array(size);
  for (let i = 0; i < size; i++) {
    const at = (i / size) * cells;
    from[i] = Math.floor(at);
    to[i] = (from[i] + 1) % cells;
    const t = at - from[i];
    ease[i] = t * t * (3 - 2 * t);
  }
  const out = new Float32Array(size * size);
  for (let y = 0; y < size; y++) {
    const upper = from[y] * cells;
    const lower = to[y] * cells;
    for (let x = 0; x < size; x++) {
      const a = value[upper + from[x]];
      const b = value[lower + from[x]];
      const top = a + (value[upper + to[x]] - a) * ease[x];
      const low = b + (value[lower + to[x]] - b) * ease[x];
      out[y * size + x] = top + (low - top) * ease[y];
    }
  }
  return out;
}

/** Four kinds of noise in one picture: folds, stains, weave and dust. */
export function noiseTexture(gl: WebGL2RenderingContext, size = 256): Texture {
  const [a, b, c, d, e] = [4, 8, 16, 32, 64].map((n) => octave(size, n));
  const data = new Uint8ClampedArray(size * size * 4);
  for (let i = 0; i < size * size; i++) {
    data[i * 4] = (a[i] * 0.5 + b[i] * 0.3 + c[i] * 0.2) * 255;
    data[i * 4 + 1] = (b[i] * 0.4 + c[i] * 0.35 + d[i] * 0.25) * 255;
    data[i * 4 + 2] = (d[i] * 0.5 + e[i] * 0.5) * 255;
    data[i * 4 + 3] = Math.random() * 255;
  }
  return uploadTexture(gl, new ImageData(data, size, size), {
    kind: "alpha",
    repeat: true,
  });
}
