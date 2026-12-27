export const TAU = Math.PI * 2;

export const clamp = (v: number, lo = 0, hi = 1) =>
  Math.min(hi, Math.max(lo, v));
export const lerp = (a: number, b: number, t: number) => a + (b - a) * t;
export const smooth = (a: number, b: number, v: number) => {
  const t = clamp((v - a) / (b - a));
  return t * t * (3 - 2 * t);
};
export const damp = (a: number, b: number, rate: number, dt: number) =>
  lerp(a, b, 1 - Math.exp(-rate * dt));
export const outBack = (t: number) =>
  1 + 2.2 * (t - 1) ** 3 + 1.2 * (t - 1) ** 2;

/** Smooth, repeatable wobble in -1..1. */
export function wobble(t: number, seed = 0) {
  return (
    Math.sin(t * 1.0 + seed * 12.9) * 0.5 +
    Math.sin(t * 2.31 + seed * 78.2) * 0.3 +
    Math.sin(t * 4.77 + seed * 37.7) * 0.2
  );
}

/** Damped spring toward a target; returns the new [value, velocity]. */
export function spring(
  value: number,
  velocity: number,
  target: number,
  stiffness: number,
  damping: number,
  dt: number
): [number, number] {
  const step = Math.min(dt, 1 / 30);
  const v =
    velocity + ((target - value) * stiffness - velocity * damping) * step;
  return [value + v * step, v];
}

/** 2D affine as [a, b, c, d, tx, ty]: x' = a*x + c*y + tx, y' = b*x + d*y + ty. */
export type Affine = [number, number, number, number, number, number];

export const affine = (
  x: number,
  y: number,
  rotation: number,
  sx: number,
  sy = sx
): Affine => {
  const c = Math.cos(rotation);
  const s = Math.sin(rotation);
  return [c * sx, s * sx, -s * sy, c * sy, x, y];
};

export const compose = (m: Affine, n: Affine): Affine => [
  m[0] * n[0] + m[2] * n[1],
  m[1] * n[0] + m[3] * n[1],
  m[0] * n[2] + m[2] * n[3],
  m[1] * n[2] + m[3] * n[3],
  m[0] * n[4] + m[2] * n[5] + m[4],
  m[1] * n[4] + m[3] * n[5] + m[5],
];

export const apply = (m: Affine, x: number, y: number): [number, number] => [
  m[0] * x + m[2] * y + m[4],
  m[1] * x + m[3] * y + m[5],
];

export const invert = (m: Affine, x: number, y: number): [number, number] => {
  const det = m[0] * m[3] - m[1] * m[2] || 1;
  const px = x - m[4];
  const py = y - m[5];
  return [(m[3] * px - m[2] * py) / det, (m[0] * py - m[1] * px) / det];
};
