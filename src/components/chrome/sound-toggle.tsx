"use client";

import { useEffect, useRef, useState } from "react";
import type { Gamelan } from "@/sound/types";
import { followShow } from "@/sound/follow-show";

/** The orchestra. Silent until somebody asks for it. */
export function SoundToggle() {
  const gamelan = useRef<Gamelan | null>(null);
  const [state, setState] = useState<"off" | "tuning" | "on">("off");

  useEffect(() => {
    if (state !== "on" || !gamelan.current) return;
    return followShow(gamelan.current);
  }, [state]);

  useEffect(() => () => gamelan.current?.dispose(), []);

  const toggle = async () => {
    if (state !== "off") {
      gamelan.current?.stop();
      return setState("off");
    }
    setState("tuning");
    try {
      if (!gamelan.current) {
        const { createGamelan } = await import("@/sound/gamelan");
        gamelan.current = createGamelan();
      }
      await gamelan.current.start();
      setState("on");
    } catch {
      setState("off");
    }
  };

  return (
    <button type="button" aria-pressed={state !== "off"} onClick={toggle}>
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
