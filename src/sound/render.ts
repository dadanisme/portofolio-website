import type { Noise, Recipe, Tone } from "./types";

function envelope(
  ctx: OfflineAudioContext,
  amp: number,
  at: number,
  attack: number,
  decay: number
): GainNode {
  const gain = ctx.createGain();
  gain.gain.setValueAtTime(0, 0);
  gain.gain.setValueAtTime(0, at);
  gain.gain.linearRampToValueAtTime(amp, at + attack);
  gain.gain.setTargetAtTime(0, at + attack, decay / 4.6);
  gain.connect(ctx.destination);
  return gain;
}

function addTone(
  ctx: OfflineAudioContext,
  [f, amp, decay, attack = 0.003, at = 0, from]: Tone,
  lfo?: GainNode
): void {
  if (f >= ctx.sampleRate * 0.45) return;
  const osc = ctx.createOscillator();
  osc.frequency.setValueAtTime(from ?? f, at);
  if (from) osc.frequency.exponentialRampToValueAtTime(f, at + 0.06);
  lfo?.connect(osc.detune);
  osc.connect(envelope(ctx, amp, at, attack, decay));
  osc.start(at);
  osc.stop(Math.min(ctx.length / ctx.sampleRate, at + attack + decay * 1.6));
}

function addNoise(
  ctx: OfflineAudioContext,
  source: AudioBuffer,
  [at, decay, amp, f, q, to, attack = 0.002]: Noise
): void {
  const src = ctx.createBufferSource();
  src.buffer = source;
  src.loop = true;
  const band = ctx.createBiquadFilter();
  band.type = "bandpass";
  band.Q.value = q;
  band.frequency.setValueAtTime(f, at);
  if (to) band.frequency.exponentialRampToValueAtTime(to, at + attack + decay);
  src.connect(band).connect(envelope(ctx, amp, at, attack, decay));
  src.start(at, Math.random() * 0.5);
  src.stop(Math.min(ctx.length / ctx.sampleRate, at + attack + decay * 1.6));
}

function finish(buffer: AudioBuffer, release: number): AudioBuffer {
  const data = buffer.getChannelData(0);
  const tail = Math.floor(release * buffer.sampleRate);
  let peak = 1e-6;
  for (let i = 0; i < data.length; i++) {
    const left = data.length - 1 - i;
    if (left < tail) data[i] *= left / tail;
    peak = Math.max(peak, Math.abs(data[i]));
  }
  for (let i = 0; i < data.length; i++) data[i] /= peak;
  return buffer;
}

export async function render({
  len,
  rate,
  tones,
  noise,
  vibrato,
  release = 0.05,
}: Recipe): Promise<AudioBuffer> {
  const ctx = new OfflineAudioContext(1, Math.ceil(len * rate), rate);
  let depth: GainNode | undefined;
  if (vibrato) {
    const lfo = ctx.createOscillator();
    depth = ctx.createGain();
    lfo.frequency.value = vibrato[0];
    depth.gain.value = vibrato[1];
    lfo.connect(depth);
    lfo.start();
  }
  for (const tone of tones) addTone(ctx, tone, depth);
  if (noise) {
    const source = ctx.createBuffer(1, rate, rate);
    const data = source.getChannelData(0);
    for (let i = 0; i < data.length; i++) data[i] = Math.random() * 2 - 1;
    for (const burst of noise) addNoise(ctx, source, burst);
  }
  return finish(await ctx.startRendering(), release);
}
