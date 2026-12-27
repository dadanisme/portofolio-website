import { Lamp } from "./lamp";
import { MoodMixer } from "./moods";
import { Pointer } from "./pointer";
import { Library } from "./puppets/library";
import { Renderer } from "./renderer";
import type { Box, Frame, Mood, Scene, SceneContext, View } from "./types";

const REST: View = { theta: 0, reach: 1, panX: 0, panY: 0 };

export class Stage {
  readonly library: Library;
  readonly renderer: Renderer;
  readonly lamp = new Lamp();
  readonly pointer = new Pointer();
  still = false;
  onSound: SceneContext["sound"] = () => {};
  onFrame: (frame: Frame) => void = () => {};
  private scenes = new Set<Scene>();
  private moods = new MoodMixer();
  private ripples = new Float32Array(12);
  private request = 0;
  private last = 0;
  private time = 0;
  private lastBusy = 0;
  private skip = false;
  private quality = 1;
  private slow = 0;
  private size = { w: 0, h: 0, density: 1 };

  constructor(
    readonly canvas: HTMLCanvasElement,
    gl: WebGL2RenderingContext
  ) {
    this.library = new Library(gl);
    this.renderer = new Renderer(gl, this.library);
  }

  add(scene: Scene) {
    this.scenes.add(scene);
    return () => {
      this.scenes.delete(scene);
      scene.dispose?.();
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
      if (this.skip) return;
      this.draw(now, idle);
    };
    this.request = requestAnimationFrame(tick);
  }

  stop() {
    cancelAnimationFrame(this.request);
    this.request = 0;
  }

  ripple(x: number, y: number, strength = 1) {
    let slot = 0;
    for (let i = 1; i < 3; i++)
      if (this.ripples[i * 4 + 3] < this.ripples[slot * 4 + 3]) slot = i;
    this.ripples.set([x, y, 0, strength], slot * 4);
    this.wake();
  }

  private fit() {
    const w = window.innerWidth;
    const h = this.canvas.clientHeight || window.innerHeight;
    const density = Math.min(window.devicePixelRatio || 1, 2) * this.quality;
    const { size } = this;
    if (w === size.w && h === size.h && density === size.density) return;
    this.size = { w, h, density };
    this.canvas.width = Math.round(w * density);
    this.canvas.height = Math.round(h * density);
    const half = Math.max(1, density * 0.8);
    this.renderer.shadow.resize(Math.round(w * half), Math.round(h * half));
    this.lamp.resize(w, h);
  }

  private tune(ms: number) {
    this.slow = this.slow * 0.96 + (ms > 22 ? 1 : 0) * 0.04;
    if (this.slow > 0.6 && this.quality > 0.5) {
      this.quality = Math.max(0.5, this.quality - 0.2);
      this.slow = 0;
    }
  }

  private box = (element: Element): Box => {
    const r = element.getBoundingClientRect();
    const { w, h } = this.size;
    return {
      x: r.left + r.width / 2 - w / 2,
      y: r.top + r.height / 2 - h / 2,
      w: r.width,
      h: r.height,
      progress: (h - r.top) / (h + r.height),
      near: r.top < h * 1.35 && r.bottom > -h * 0.35,
    };
  };

  private draw(now: number, idle: boolean) {
    const elapsed = now - this.last;
    this.last = now;
    if (!idle && elapsed < 200) this.tune(elapsed);
    const dt = Math.min(elapsed / 1000, 0.05);
    this.fit();
    if (!this.still) this.time += dt;
    const { w, h, density } = this.size;
    for (let i = 0; i < 3; i++) {
      this.ripples[i * 4 + 2] += dt;
      if (this.ripples[i * 4 + 2] > 2.4) this.ripples[i * 4 + 3] = 0;
    }
    const view = { ...REST };
    const frame: Frame = {
      dt,
      time: this.time,
      width: w,
      height: h,
      unit: Math.min(h, w * 1.25),
      narrow: w < 760,
      side: 0,
      still: this.still,
      pointer: this.pointer.state,
    };
    const mood: Mood = { name: "night", amount: 0 };
    const context: SceneContext = {
      frame,
      view,
      mood,
      dye: { x: 0, y: 0, radius: 0, amount: 0 },
      spot: { x: 0, y: 0, radius: 1, strength: 0 },
      lift: { value: 0 },
      box: this.box,
      ripple: (x, y, s) => this.ripple(x, y, s),
      sound: (name, options) => this.onSound(name, options),
    };
    const puppets = [];
    for (const scene of this.scenes)
      if (scene.update(context)) puppets.push(...scene.puppets);
    frame.side = 0.5 - 0.5 * Math.cos(view.theta);
    this.lamp.update(frame);
    this.moods.update(mood, dt, this.still);
    this.pointer.settle(dt);
    this.renderer.render({
      frame,
      view,
      lamp: this.lamp,
      mood: this.moods,
      dye: context.dye,
      spot: context.spot,
      ripples: this.ripples,
      lift: context.lift.value,
      puppets,
      density,
    });
    this.onFrame(frame);
  }

  dispose() {
    this.stop();
    this.scenes.forEach((s) => s.dispose?.());
    this.scenes.clear();
    this.pointer.dispose();
    this.renderer.cloth.dispose();
    this.library.dispose();
  }
}
