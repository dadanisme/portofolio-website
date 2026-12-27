import type { Act, Gamelan, Strike } from "./types";

/** The part of the night each section belongs to. */
const ACTS: [selector: string, act: Act, intensity: number][] = [
  ["[data-scene=overture]", 0, 0.1],
  ["#behind", 0, 0.3],
  ["#ogmo", 0, 0.2],
  ["#nouveau", 0, 0.35],
  ["#battle", 1, 0.75],
  ["#titik-malam", 1, 0.45],
  ["#kingdom", 2, 0.4],
  ["#row", 2, 0.25],
  ["#career", 3, 0.1],
  ["#contact", 3, 0],
];

/** Lets the music follow the section in view, and passes on the stage's cues. */
export function followShow(gamelan: Gamelan): () => void {
  const watch = new IntersectionObserver(
    (entries) => {
      for (const { isIntersecting, target } of entries) {
        if (!isIntersecting) continue;
        const cue = ACTS.find(([selector]) => target.matches(selector));
        if (!cue) continue;
        gamelan.setAct(cue[1]);
        gamelan.setIntensity(cue[2]);
      }
    },
    { rootMargin: "-45% 0px -45% 0px" }
  );
  for (const [selector] of ACTS) {
    const section = document.querySelector(selector);
    if (section) watch.observe(section);
  }
  const strike = (event: Event) => {
    const { name, options } = (event as CustomEvent).detail;
    gamelan.strike(name as Strike, options);
  };
  window.addEventListener("stage:sound", strike);
  return () => {
    watch.disconnect();
    window.removeEventListener("stage:sound", strike);
  };
}
