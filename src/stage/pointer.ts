import type { Frame } from "./types";

/** Follows the mouse, or a finger while it is down. Never blocks scrolling. */
export class Pointer {
  readonly state: Frame["pointer"] = { x: 0, y: 0, vx: 0, vy: 0, live: false };
  lastMove = 0;
  private abort = new AbortController();

  constructor() {
    const options = { passive: true, signal: this.abort.signal };
    const move = (e: PointerEvent) => {
      const x = e.clientX - window.innerWidth / 2;
      const y = e.clientY - window.innerHeight / 2;
      const { state } = this;
      if (state.live) {
        state.vx += (x - state.x) * 0.5;
        state.vy += (y - state.y) * 0.5;
      }
      state.x = x;
      state.y = y;
      state.live = true;
      this.lastMove = performance.now();
    };
    window.addEventListener("pointermove", move, options);
    window.addEventListener("pointerdown", move, options);
    const release = (e: PointerEvent) => {
      if (e.pointerType !== "mouse") this.state.live = false;
    };
    window.addEventListener("pointerup", release, options);
    window.addEventListener("pointercancel", release, options);
    document.addEventListener(
      "mouseleave",
      () => (this.state.live = false),
      options
    );
  }

  settle(dt: number) {
    const keep = Math.exp(-9 * dt);
    this.state.vx *= keep;
    this.state.vy *= keep;
  }

  dispose() {
    this.abort.abort();
  }
}
