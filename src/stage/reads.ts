import type { Box } from "./types";

const SLOTS = 4;
const VISIBLE = { visibilityProperty: true, opacityProperty: true };

/** The text blocks on screen, so the cloth can stay light under them. */
export class Reads {
  readonly data = new Float32Array(SLOTS * 4);
  private used = 0;

  begin() {
    this.data.fill(0);
    this.used = 0;
  }

  add(texts: Element[], box: (e: Element) => Box, height: number) {
    for (const element of texts) {
      if (this.used === SLOTS) return;
      const b = box(element);
      if (!b.h || Math.abs(b.y) - b.h / 2 > height / 2) continue;
      if (element.checkVisibility?.(VISIBLE) === false) continue;
      this.data.set([b.x, b.y, b.w / 2, b.h / 2], this.used * 4);
      this.used++;
    }
  }
}
