import type { Bank } from "./bank";

const MAX_VOICES = 28;

export interface Note {
  gain: number;
  pan?: number;
  rate?: number;
  /** A new note on the same damper mutes the previous one, as a player's hand would. */
  damper?: string;
  ring?: number;
}

interface Voice {
  src: AudioBufferSourceNode;
  amp: GainNode;
  at: number;
  end: number;
  keep: boolean;
}

function room(ctx: BaseAudioContext): AudioBuffer {
  const length = Math.floor(ctx.sampleRate * 1.6);
  const impulse = ctx.createBuffer(2, length, ctx.sampleRate);
  for (let ch = 0; ch < 2; ch++) {
    const data = impulse.getChannelData(ch);
    let low = 0;
    for (let i = 0; i < length; i++) {
      low += 0.35 * (Math.random() * 2 - 1 - low);
      data[i] = low * (1 - i / length) ** 3.5;
    }
  }
  return impulse;
}

const filter = (
  ctx: BaseAudioContext,
  type: BiquadFilterType,
  f: number,
  gain = 0
): BiquadFilterNode =>
  new BiquadFilterNode(ctx, { type, frequency: f, gain, Q: 0.7 });

export function createMixer(ctx: BaseAudioContext, bank: Bank) {
  const input = new GainNode(ctx, { gain: 0.74 });
  const output = ctx.createGain();
  const limiter = new DynamicsCompressorNode(ctx, {
    threshold: -9,
    knee: 3,
    ratio: 20,
    attack: 0.002,
    release: 0.3,
  });
  const low = filter(ctx, "highpass", 42);
  const high = filter(ctx, "highshelf", 5500, -6);
  const reverb = new ConvolverNode(ctx, { buffer: room(ctx) });
  const send = new GainNode(ctx, { gain: 0.3 });
  input.connect(low);
  input
    .connect(send)
    .connect(reverb)
    .connect(filter(ctx, "highpass", 180))
    .connect(low);
  low.connect(high).connect(limiter).connect(output).connect(ctx.destination);

  let voices: Voice[] = [];
  const dampers = new Map<string, Voice>();

  const silence = (voice: Voice, at: number, tau: number): void => {
    voice.amp.gain.setTargetAtTime(0, at, tau);
    voice.end = Math.min(voice.end, at + tau * 7);
    voice.src.stop(voice.end);
  };

  return {
    output: output.gain,
    /** Returns how many voices are sounding at `at`. */
    play(
      name: string,
      at: number,
      { gain, pan = 0, rate = 1, damper, ring = 0.09 }: Note
    ): number {
      const buffer = bank.get(name);
      if (!buffer) return 0;
      voices = voices.filter((v) => v.end > at);
      if (voices.length >= MAX_VOICES) {
        const oldest = voices.reduce((a, b) =>
          (b.keep ? Infinity : b.at) < (a.keep ? Infinity : a.at) ? b : a
        );
        silence(oldest, at, 0.02);
        voices = voices.filter((v) => v !== oldest);
      }
      const src = new AudioBufferSourceNode(ctx, {
        buffer,
        playbackRate: rate,
      });
      const amp = new GainNode(ctx, { gain });
      src
        .connect(amp)
        .connect(new StereoPannerNode(ctx, { pan }))
        .connect(input);
      src.start(at);
      const voice: Voice = {
        src,
        amp,
        at,
        end: at + buffer.duration / rate,
        keep: name === "gong",
      };
      voices.push(voice);
      if (damper) {
        const previous = dampers.get(damper);
        if (previous && previous.end > at) silence(previous, at, ring);
        dampers.set(damper, voice);
      }
      return voices.length;
    },
    cut(at: number): void {
      for (const voice of voices) voice.src.stop(at);
      voices = [];
      dampers.clear();
    },
  };
}

export type Mixer = ReturnType<typeof createMixer>;
