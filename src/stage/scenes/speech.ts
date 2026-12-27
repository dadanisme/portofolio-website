import type { Frame } from "../types";

interface Line {
  words: HTMLElement[];
  who: string;
  start: number;
  end: number;
}

const WORD = 0.27;
const PAUSE = 1.1;
const REST = 3.4;

/** Plays the caption lines word by word and says who is speaking. */
export class Speech {
  speaker = "";
  private lines: Line[] = [];
  private length = 0;
  private clock = 0;

  constructor(list: Element | null) {
    let at = 0.8;
    for (const item of list?.querySelectorAll<HTMLElement>("li") ?? []) {
      const line = item.querySelector<HTMLElement>("[data-part=line]")!;
      const words = split(line);
      const end = at + words.length * WORD;
      const who = item.dataset.who ?? "";
      this.lines.push({ words, who, start: at, end });
      at = end + PAUSE;
    }
    this.length = at + REST;
  }

  update({ dt, still }: Frame, active: boolean) {
    if (still) {
      this.speaker = "";
      this.show(Infinity);
      return;
    }
    if (active) this.clock = (this.clock + dt) % this.length;
    this.show(this.clock);
    const now = this.lines.find(
      ({ start, end }) => this.clock >= start && this.clock < end
    );
    this.speaker = active && now ? now.who : "";
  }

  private show(clock: number) {
    for (const { words, start } of this.lines)
      words.forEach((word, i) => {
        const said = clock >= start + i * WORD ? "yes" : "no";
        if (word.dataset.said !== said) word.dataset.said = said;
      });
  }
}

function split(line: HTMLElement) {
  if (line.dataset.split) return [...line.children] as HTMLElement[];
  const words = (line.textContent ?? "").split(/\s+/).filter(Boolean);
  line.dataset.split = "yes";
  line.textContent = "";
  return words.map((text) => {
    const word = document.createElement("span");
    word.textContent = `${text} `;
    line.append(word);
    return word;
  });
}
