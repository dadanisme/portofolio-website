import { damp, wobble } from "./math";
import type { Frame } from "./types";

/** The oil lamp. It hangs behind the cloth and drifts toward the pointer. */
export class Lamp {
  x = 0;
  y = 0;
  z = 900;
  restX = 0;
  restY = 0;
  power = 1;
  radius = 8;
  /** Extra pull requested by a scene, in pixels. */
  pullX = 0;
  pullY = 0;
  private ignition = 0;

  resize(width: number, height: number) {
    this.z = (width + height) * 0.41;
    this.restX = 0;
    this.restY = -height * 0.1;
    this.radius = 5 + (width + height) * 0.0016;
    if (!this.ignition) {
      this.x = this.restX;
      this.y = this.restY;
    }
  }

  update(frame: Frame) {
    const { pointer, width, height, still, dt, time } = frame;
    let tx = this.restX + this.pullX;
    let ty = this.restY + this.pullY;
    if (!still) {
      if (pointer.live) {
        tx += pointer.x * 0.3;
        ty += pointer.y * 0.22;
      } else {
        tx += Math.sin(time * 0.31) * width * 0.035;
        ty += Math.sin(time * 0.47) * height * 0.018;
      }
    }
    this.x = still ? tx : damp(this.x, tx, 3.2, dt);
    this.y = still ? ty : damp(this.y, ty, 3.2, dt);
    this.ignition = Math.min(1, this.ignition + dt * 1.4);
    const flicker = still
      ? 0
      : wobble(time * 5.1, 1) * 0.022 + wobble(time * 13.7, 4) * 0.012;
    const catchFire = this.ignition ** 2 * (3 - 2 * this.ignition);
    this.power = (0.55 + 0.45 * catchFire) * (1.02 + flicker);
    this.pullX = 0;
    this.pullY = 0;
  }
}
