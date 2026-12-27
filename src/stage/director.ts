import { boot, type Booted } from "./boot";
import type { Scene } from "./types";

type Factory = (root: HTMLElement) => Scene;

/** Every element with data-scene="name" gets the matching scene module. */
const SCENES: Record<string, () => Promise<{ create: Factory }>> = {
  overture: () => import("./scenes/overture"),
};

/** Connects the page's sections to the stage, and reconnects after navigation. */
export class Director {
  private live = new Map<HTMLElement, () => void>();
  private stage: Booted["stage"];
  private abort = new AbortController();

  private constructor(booted: Booted) {
    this.stage = booted.stage;
    const options = { passive: true, signal: this.abort.signal };
    window.addEventListener("scroll", () => this.stage.wake(), options);
    window.addEventListener("resize", () => this.stage.wake(), options);
    document.addEventListener(
      "visibilitychange",
      () => (document.hidden ? this.stage.stop() : this.stage.start()),
      options
    );
  }

  static open(canvas: HTMLCanvasElement) {
    const booted = boot(canvas);
    return booted && new Director(booted);
  }

  get core() {
    return this.stage;
  }

  setStill(still: boolean) {
    this.stage.still = still;
    this.stage.wake();
  }

  async scan() {
    const found = new Set(
      document.querySelectorAll<HTMLElement>("[data-scene]")
    );
    for (const [element, remove] of this.live)
      if (!found.has(element)) {
        remove();
        this.live.delete(element);
      }
    await Promise.all(
      [...found].map(async (element) => {
        const load = SCENES[element.dataset.scene ?? ""];
        if (!load || this.live.has(element)) return;
        this.live.set(element, () => {});
        const { create } = await load();
        if (!element.isConnected) return void this.live.delete(element);
        this.live.set(element, this.stage.add(create(element)));
        this.stage.wake();
      })
    );
    this.stage.start();
  }

  close() {
    this.abort.abort();
    this.stage.dispose();
  }
}
