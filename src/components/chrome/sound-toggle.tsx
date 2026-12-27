"use client";

import { usePathname } from "next/navigation";
import { useEffect, useEffectEvent, useRef, useState } from "react";
import { followShow } from "@/sound/follow-show";
import type { Gamelan } from "@/sound/types";

/** The orchestra. Silent until somebody presses this button or starts the show. */
export function SoundToggle() {
  const speaker = useRef<AudioContext | null>(null);
  const gamelan = useRef<Gamelan | null>(null);
  const wanted = useRef(false);
  const path = usePathname();
  const [state, setState] = useState<"off" | "tuning" | "on">("off");

  // Every page brings new sections, so the music looks for them again.
  useEffect(() => {
    if (state !== "on" || !gamelan.current) return;
    return followShow(gamelan.current);
  }, [state, path]);

  useEffect(() => () => gamelan.current?.dispose(), []);

  const hush = () => {
    wanted.current = false;
    if (gamelan.current) gamelan.current.stop();
    else void speaker.current?.suspend();
    setState("off");
  };

  const play = async () => {
    if (wanted.current) return;
    wanted.current = true;
    setState("tuning");
    try {
      // Safari opens the sound only during the click, not after a download.
      speaker.current ??= new AudioContext({ latencyHint: "playback" });
      void speaker.current.resume();
      const { createGamelan } = await import("@/sound/gamelan");
      gamelan.current ??= createGamelan(speaker.current);
      if (!wanted.current) return;
      await gamelan.current.start();
      if (wanted.current) setState("on");
    } catch {
      hush();
    }
  };

  const begin = useEffectEvent(() => void play());
  useEffect(() => {
    const start = () => begin();
    window.addEventListener("sound:start", start);
    return () => window.removeEventListener("sound:start", start);
  }, []);

  return (
    <button
      type="button"
      aria-pressed={state !== "off"}
      onClick={() => (state === "off" ? void play() : hush())}
    >
      <svg
        viewBox="0 0 24 24"
        aria-hidden="true"
        fill="none"
        stroke="currentColor"
        strokeWidth="2"
      >
        <path d="M4 9.5v5h3.5L12 18.5v-13L7.5 9.5Z" fill="currentColor" />
        {state === "off" ? (
          <path d="m15.5 9.5 5 5m0-5-5 5" />
        ) : (
          <path d="M15.5 9a4.5 4.5 0 0 1 0 6M18 6.5a8 8 0 0 1 0 11" />
        )}
      </svg>
      <span>{state === "tuning" ? "Tuning" : "Sound"}</span>
    </button>
  );
}
