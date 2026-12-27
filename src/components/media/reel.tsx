"use client";

import { useEffect, useRef, useState } from "react";
import type { Media } from "@/content/media";

export interface Take {
  label: string;
  clip: Media;
  poster: string;
  /** Lighter file for small screens. */
  small?: string;
}

/** Plays silent clips in view, with a pause button and a list to choose from. */
export function Reel({ takes, name }: { takes: Take[]; name: string }) {
  const video = useRef<HTMLVideoElement>(null);
  const [at, setAt] = useState(0);
  const [playing, setPlaying] = useState(false);
  const [held, setHeld] = useState(false);
  const { clip, poster, small, label } = takes[at];

  useEffect(() => {
    const element = video.current;
    if (!element) return;
    const calm = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    const still = document.documentElement.dataset.motion === "still";
    const watch = new IntersectionObserver(
      ([entry]) => {
        if (!entry.isIntersecting) element.pause();
        else if (!held && !calm && !still) void element.play().catch(() => {});
      },
      { threshold: 0.35 }
    );
    watch.observe(element);
    return () => watch.disconnect();
  }, [at, held]);

  const toggle = () => {
    const element = video.current;
    if (!element) return;
    setHeld(!element.paused);
    if (element.paused) void element.play();
    else element.pause();
  };

  return (
    <figure className="reel" data-part="vat">
      <div className="reel-frame">
        <video
          key={clip.src}
          ref={video}
          width={clip.w}
          height={clip.h}
          poster={poster}
          muted
          loop
          playsInline
          preload="none"
          aria-label={`${name}: ${clip.alt}`}
          onPlay={() => setPlaying(true)}
          onPause={() => setPlaying(false)}
        >
          {small && (
            <source src={small} media="(max-width: 760px)" type="video/mp4" />
          )}
          <source src={clip.files?.[0]} type="video/mp4" />
        </video>
      </div>
      <figcaption>
        <button type="button" className="button button-small" onClick={toggle}>
          {playing ? "Pause" : "Play"}
          <span className="sr-only"> {label}</span>
        </button>
        <ul aria-label="Clips">
          {takes.map((take, i) => (
            <li key={take.label}>
              <button
                type="button"
                aria-pressed={i === at}
                onClick={() => {
                  setHeld(false);
                  setAt(i);
                }}
              >
                {take.label}
              </button>
            </li>
          ))}
        </ul>
      </figcaption>
    </figure>
  );
}
