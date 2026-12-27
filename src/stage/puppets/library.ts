import { loadTexture, type Texture } from "../gl/texture";

interface Sheet {
  mask?: Texture;
  paint?: Texture;
  asked: { mask?: boolean; paint?: boolean };
}

/** Loads puppet sheets on demand: leather first, colour only when needed. */
export class Library {
  private sheets = new Map<string, Sheet>();
  private gone = false;

  constructor(
    private gl: WebGL2RenderingContext,
    private base = "/puppets"
  ) {}

  want(id: string, paint = false): Sheet {
    let sheet = this.sheets.get(id);
    if (!sheet) {
      sheet = { asked: {} };
      this.sheets.set(id, sheet);
    }
    if (!sheet.asked.mask) this.load(id, sheet, "mask");
    if (paint && !sheet.asked.paint && sheet.mask)
      this.load(id, sheet, "paint");
    return sheet;
  }

  ready(ids: string[]) {
    return ids.every((id) => this.want(id).mask);
  }

  dispose() {
    this.gone = true;
    for (const { mask, paint } of this.sheets.values())
      for (const t of [mask, paint]) if (t) this.gl.deleteTexture(t.handle);
    this.sheets.clear();
  }

  private load(id: string, sheet: Sheet, layer: "mask" | "paint") {
    sheet.asked[layer] = true;
    loadTexture(this.gl, `${this.base}/${id}.${layer}.webp`, {
      kind: layer === "mask" ? "mask" : "colour",
    })
      .then((texture) => {
        if (this.gone) this.gl.deleteTexture(texture.handle);
        else sheet[layer] = texture;
      })
      .catch(() => {
        window.setTimeout(() => (sheet.asked[layer] = false), 4000);
      });
  }
}
