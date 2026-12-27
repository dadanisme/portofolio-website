/** Reads the KVX1 model made by the voxel build script (already gunzipped). */
export interface KingdomModel {
  /** size of one voxel in blocks; the two models share the same block space */
  voxel: number;
  origin: [number, number, number];
  radius: number;
  height: number;
  /** the sea map covers -half..half blocks on x and z */
  half: number;
  mapSize: number;
  count: number;
  /** 12 bytes per quad: int16 x y z, uint8 w h colour face|shadow ao pad */
  quads: ArrayBuffer;
  palette: Uint8Array;
  sea: Uint8Array;
}

const HEADER = 48;
const STRIDE = 12;

export function decodeKingdom(data: ArrayBuffer): KingdomModel {
  const view = new DataView(data);
  const bytes = new Uint8Array(data);
  const magic = String.fromCharCode(...bytes.subarray(0, 4));
  if (magic !== "KVX1") throw new Error("Not a kingdom model");
  const count = view.getUint32(4, true);
  const colours = view.getUint32(8, true);
  const mapSize = view.getUint32(12, true);
  const float = (at: number) => view.getFloat32(at, true);
  const palette = bytes.slice(HEADER, HEADER + colours * 4);

  let at = HEADER + colours * 4;
  const column = () => bytes.subarray(at, (at += count));
  const quads = new ArrayBuffer(count * STRIDE);
  const cells = new Int16Array(quads);
  const out = new Uint8Array(quads);
  for (let axis = 0; axis < 3; axis++) {
    const low = column();
    const high = column();
    let value = 0;
    for (let i = 0; i < count; i++) {
      value = (value + low[i] + (high[i] << 8)) & 0xffff;
      cells[(i * STRIDE) / 2 + axis] = value;
    }
  }
  for (let field = 6; field < 11; field++) {
    const source = column();
    for (let i = 0; i < count; i++) out[i * STRIDE + field] = source[i];
  }

  return {
    voxel: float(16),
    origin: [float(20), float(24), float(28)],
    radius: float(32),
    height: float(36),
    half: float(44),
    mapSize,
    count,
    quads,
    palette,
    sea: bytes.slice(at, at + mapSize * mapSize * 2),
  };
}
