export type KingdomView = {
  /** drawing buffer pixels */
  width: number;
  height: number;
  yaw: number;
  pitch: number;
  distance: number;
  centre: [number, number, number];
  /** clip-space offset of the picture */
  shiftX: number;
  shiftY: number;
  /** 0 just before sunrise, 1 sun is up */
  dawn: number;
  /** seconds, frozen when the visitor asks for no motion */
  time: number;
};

/** tangent of half the vertical field of view */
const LENS = Math.tan((32 * Math.PI) / 360);

/** Orbit camera: basis for the sky rays and a column-major clip matrix for the voxels. */
export function orbit(o: KingdomView, reach: number) {
  const [cy, sy] = [Math.cos(o.yaw), Math.sin(o.yaw)];
  const [cp, sp] = [Math.cos(o.pitch), Math.sin(o.pitch)];
  const back = [sy * cp, sp, cy * cp];
  const right = [cy, 0, -sy];
  const up = [-sy * sp, cp, -cy * sp];
  const fwd = back.map((v) => -v);
  const eye = o.centre.map((v, i) => v + back[i] * o.distance);
  const lens = [(LENS * o.width) / o.height, LENS];

  const near = Math.max(o.distance - reach, o.distance * 0.08);
  const far = o.distance + reach;
  const dot = (a: number[]) => a[0] * eye[0] + a[1] * eye[1] + a[2] * eye[2];
  // the picture offset is applied in clip space
  const row = (axis: number[], scale: number, shift: number) => [
    ...axis.map((v, i) => v * scale + fwd[i] * shift),
    -dot(axis) * scale - dot(fwd) * shift,
  ];
  const z = row(fwd, (far + near) / (far - near), 0);
  z[3] -= (2 * far * near) / (far - near);
  const rows = [
    row(right, 1 / lens[0], o.shiftX),
    row(up, 1 / lens[1], o.shiftY),
    z,
    row(fwd, 1, 0),
  ];
  const clip = new Float32Array(
    [0, 1, 2, 3].flatMap((c) => rows.map((r) => r[c]))
  );

  return {
    eye,
    right,
    up,
    fwd,
    lens,
    clip,
    horizon: o.shiftY + sp / cp / LENS,
  };
}
