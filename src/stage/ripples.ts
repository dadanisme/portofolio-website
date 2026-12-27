const SLOTS = 3;

/** Up to three rings running through the cloth, as x, y, age and strength. */
export class Ripples {
  readonly data = new Float32Array(SLOTS * 4);

  add(x: number, y: number, strength: number) {
    let slot = 0;
    for (let i = 1; i < SLOTS; i++)
      if (this.data[i * 4 + 3] < this.data[slot * 4 + 3]) slot = i;
    this.data.set([x, y, 0, strength], slot * 4);
  }

  update(dt: number) {
    for (let i = 0; i < SLOTS; i++) {
      this.data[i * 4 + 2] += dt;
      if (this.data[i * 4 + 2] > 2.4) this.data[i * 4 + 3] = 0;
    }
  }
}
