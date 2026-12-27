/** Keeps the canvas at the right size, and lowers its density when it is slow. */
export class Viewport {
  width = 0;
  height = 0;
  density = 1;
  private quality = 1;
  private slow = 0;
  private tint = "";

  constructor(private canvas: HTMLCanvasElement) {}

  /** Returns true when the drawing buffer changed. */
  fit() {
    const w = window.innerWidth;
    const h = this.canvas.clientHeight || window.innerHeight;
    const density = Math.min(window.devicePixelRatio || 1, 2) * this.quality;
    if (w === this.width && h === this.height && density === this.density)
      return false;
    this.width = w;
    this.height = h;
    this.density = density;
    this.canvas.width = Math.round(w * density);
    this.canvas.height = Math.round(h * density);
    return true;
  }

  /** Safari paints its bars like the element beside them, so tell it which. */
  edge(tint: string) {
    if (tint !== this.tint) this.canvas.style.backgroundColor = tint;
    this.tint = tint;
  }

  /** Watches frame times in milliseconds. */
  tune(ms: number) {
    this.slow = this.slow * 0.96 + (ms > 22 ? 1 : 0) * 0.04;
    if (this.slow > 0.6 && this.quality > 0.5) {
      this.quality = Math.max(0.5, this.quality - 0.2);
      this.slow = 0;
    }
  }
}
