import { boot } from "./boot";
import { SCENES } from "./scenes";
import type { Stage } from "./stage";

/** Connects the page's sections to the stage, and reconnects after navigation. */
export class Director {
  private live = new Map<HTMLElement, () => void>();
  private abort = new AbortController();

  private constructor(readonly stage: Stage) {
    const options = { passive: true, signal: this.abort.signal };
    this.stage.onSound = (name, options) => {
      const detail = { name, options };
      window.dispatchEvent(new CustomEvent("stage:sound", { detail }));
    };
    window.addEventListener("scroll", () => this.stage.wake(), options);
    window.addEventListener("resize", () => this.stage.wake(), options);
    window.addEventListener("keydown", () => this.stage.wake(), options);
    window.addEventListener("stage:wake", () => this.stage.wake(), options);
    document.addEventListener(
      "visibilitychange",
      () => (document.hidden ? this.stage.stop() : this.stage.start()),
      options
    );
  }

  static async open(canvas: HTMLCanvasElement) {
    const stage = await boot(canvas);
    return stage && new Director(stage);
  }

  setStill(still: boolean) {
    this.stage.still = still;
    this.stage.wake();
  }

  /** Every element with data-scene="name" gets the matching scene module. */
  async scan() {
    const found = new Set(
      document.querySelectorAll<HTMLElement>("[data-scene]")
    );
    for (const [element, remove] of this.live)
      if (!found.has(element)) {
        remove();
        this.live.delete(element);
      }
    await Promise.all([...found].map((element) => this.place(element)));
    this.stage.start();
  }

  private async place(element: HTMLElement) {
    const load = SCENES[element.dataset.scene ?? ""];
    if (!load || this.live.has(element)) return;
    this.live.set(element, () => {});
    const { create } = await load();
    if (!element.isConnected) return void this.live.delete(element);
    const texts = [...element.querySelectorAll("[data-read]")];
    const scene = create(element, this.stage);
    this.live.set(element, this.stage.add({ scene, texts }));
    this.stage.wake();
  }

  close() {
    this.abort.abort();
    this.stage.dispose();
  }
}
