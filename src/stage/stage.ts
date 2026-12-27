import { clearStage } from "./context";
import { Furniture } from "./furniture";
import { Lamp } from "./lamp";
import { MoodMixer } from "./moods";
import { Pointer } from "./pointer";
import { Library } from "./puppets/library";
import { Reads } from "./reads";
import { isOpen, Renderer } from "./renderer";
import { Ripples } from "./ripples";
import type { Box, Frame, Placed, SceneContext } from "./types";
import { Viewport } from "./viewport";

export class Stage {
  readonly library: Library;
  readonly renderer: Renderer;
  readonly lamp = new Lamp();
  readonly pointer = new Pointer();
  still = false;
  onSound: SceneContext["sound"] = () => {};
  private placed = new Set<Placed>();
  private moods = new MoodMixer();
  private furniture = new Furniture();
  private ripples = new Ripples();
  private reads = new Reads();
  private viewport: Viewport;
  private request = 0;
  private last = 0;
  private time = 0;
  private lastBusy = 0;
  private skip = false;

  constructor(canvas: HTMLCanvasElement, gl: WebGL2RenderingContext) {
    this.viewport = new Viewport(canvas);
    this.library = new Library(gl);
    this.renderer = new Renderer(gl, this.library);
  }

  add(placed: Placed) {
    this.placed.add(placed);
    return () => {
      this.placed.delete(placed);
      placed.scene.dispose?.();
    };
  }

  /** Something moved: render at full rate for a while. */
  wake() {
    this.lastBusy = performance.now();
  }

  start() {
    if (this.request) return;
    this.last = performance.now();
    this.wake();
    const tick = (now: number) => {
      this.request = requestAnimationFrame(tick);
      const idle = now - Math.max(this.lastBusy, this.pointer.lastMove) > 3500;
      this.skip = idle && !this.skip;
      if (!this.skip) this.draw(now, idle);
    };
    this.request = requestAnimationFrame(tick);
  }

  stop() {
    cancelAnimationFrame(this.request);
    this.request = 0;
  }

  private tools = {
    box: (element: Element): Box => {
      const r = element.getBoundingClientRect();
      const { width: w, height: h } = this.viewport;
      return {
        x: r.left + r.width / 2 - w / 2,
        y: r.top + r.height / 2 - h / 2,
        w: r.width,
        h: r.height,
        progress: (h - r.top) / (h + r.height),
        near: r.top < h * 1.35 && r.bottom > -h * 0.35,
      };
    },
    ripple: (x: number, y: number, strength = 1) => {
      this.ripples.add(x, y, strength);
      this.wake();
    },
    sound: (name: string, options?: { gain?: number; pan?: number }) =>
      this.onSound(name, options),
  };

  private fit() {
    if (!this.viewport.fit()) return;
    const { width, height, density } = this.viewport;
    const half = Math.max(1, density * 0.8);
    const { shadow } = this.renderer;
    shadow.resize(Math.round(width * half), Math.round(height * half));
    this.lamp.resize(width, height);
  }

  private frame(dt: number): Frame {
    const { width, height } = this.viewport;
    const unit = Math.min(height, width * 1.25);
    const { time, still, pointer } = this;
    const size = { width, height, unit, narrow: width < 760 };
    return { dt, time, side: 0, still, pointer: pointer.state, ...size };
  }

  private draw(now: number, idle: boolean) {
    const elapsed = now - this.last;
    this.last = now;
    if (!idle && elapsed < 200) this.viewport.tune(elapsed);
    const dt = Math.min(elapsed / 1000, 0.05);
    this.fit();
    if (!this.still) this.time += dt;
    this.ripples.update(dt);
    this.reads.begin();
    const context = clearStage(this.frame(dt), this.tools);
    const { frame, view, dye, spot, lift, backdrop } = context;
    const puppets = [];
    for (const { scene, texts } of this.placed) {
      if (!scene.update(context)) continue;
      puppets.push(...scene.puppets);
      this.reads.add(texts, this.tools.box, frame.height);
    }
    frame.side = 0.5 - 0.5 * Math.cos(view.theta);
    this.lamp.update(frame, context.cue);
    if (isOpen(view)) {
      this.furniture.update(frame, this.lamp);
      puppets.push(...this.furniture.puppets);
    }
    this.moods.update(context.mood, dt, this.still);
    this.pointer.settle(dt);
    this.viewport.edge(backdrop.tint || (isOpen(view) ? "#140805" : "#8a1812"));
    this.renderer.render({
      ...{ frame, view, puppets, dye, spot },
      ...{ lamp: this.lamp, mood: this.moods },
      ...{ ripples: this.ripples.data, reads: this.reads.data },
      ...{ lift: lift.value, backdrop: backdrop.draw },
      density: this.viewport.density,
    });
  }

  dispose() {
    this.stop();
    this.placed.forEach(({ scene }) => scene.dispose?.());
    this.placed.clear();
    this.pointer.dispose();
    this.renderer.cloth.dispose();
    this.library.dispose();
  }
}
