import { loadBank } from "./bank";
import { createConductor } from "./conductor";
import { STRIKE_GAIN } from "./effects";
import { createMixer, type Mixer } from "./mixer";
import type { Act, Gamelan } from "./types";

export type { Gamelan, Strike } from "./types";

const AHEAD = 0.3;
const TICK_MS = 100;

interface Engine {
  ctx: AudioContext;
  mixer: Mixer;
  conductor: ReturnType<typeof createConductor>;
  ready: Promise<void>;
}

export function createGamelan(): Gamelan {
  let engine: Engine | undefined;
  let running = false;
  let act: Act = 0;
  let intensity = 0;
  let timer: ReturnType<typeof setInterval> | undefined;
  let sleep: ReturnType<typeof setTimeout> | undefined;

  const build = (): Engine => {
    const ctx = new AudioContext({ latencyHint: "playback" });
    const { bank, ready, complete } = loadBank();
    complete.catch(() => {});
    const mixer = createMixer(ctx, bank);
    mixer.output.value = 0;
    const conductor = createConductor(mixer);
    conductor.setAct(act);
    conductor.setIntensity(intensity);
    return { ctx, mixer, conductor, ready };
  };

  const halt = (): void => {
    clearInterval(timer);
    timer = undefined;
  };

  const pulse = (): void => {
    if (!engine || !running || timer !== undefined || document.hidden) return;
    const { ctx, conductor } = engine;
    conductor.cue(ctx.currentTime + 0.1);
    const tick = () => conductor.scheduleUntil(ctx.currentTime + AHEAD);
    tick();
    timer = setInterval(tick, TICK_MS);
  };

  const onVisibility = (): void => (document.hidden ? halt() : pulse());

  const fade = (to: number, seconds: number): void => {
    if (!engine) return;
    const { ctx, mixer } = engine;
    mixer.output.cancelScheduledValues(ctx.currentTime);
    mixer.output.setValueAtTime(mixer.output.value, ctx.currentTime);
    mixer.output.linearRampToValueAtTime(to, ctx.currentTime + seconds);
  };

  return {
    get running() {
      return running;
    },
    async start() {
      if (running || typeof window === "undefined") return;
      running = true;
      clearTimeout(sleep);
      const current = (engine ??= build());
      document.addEventListener("visibilitychange", onVisibility);
      await current.ctx.resume();
      await current.ready;
      if (!running || engine !== current) return;
      fade(1, 2);
      pulse();
    },
    stop() {
      if (!running || !engine) return;
      running = false;
      halt();
      document.removeEventListener("visibilitychange", onVisibility);
      const { ctx, mixer } = engine;
      fade(0, 0.8);
      mixer.cut(ctx.currentTime + 0.85);
      sleep = setTimeout(() => void ctx.suspend(), 900);
    },
    setAct(next) {
      act = next;
      engine?.conductor.setAct(next);
    },
    setIntensity(value) {
      intensity = value;
      engine?.conductor.setIntensity(value);
    },
    strike(kind, { gain = 1, pan = 0, pitch = 1 } = {}) {
      if (!running || !engine) return;
      const rate = pitch * (0.985 + Math.random() * 0.03);
      engine.mixer.play(kind, engine.ctx.currentTime + 0.005, {
        gain: gain * STRIKE_GAIN[kind],
        pan,
        rate,
      });
    },
    dispose() {
      running = false;
      halt();
      clearTimeout(sleep);
      if (typeof document !== "undefined")
        document.removeEventListener("visibilitychange", onVisibility);
      void engine?.ctx.close();
      engine = undefined;
    },
  };
}
