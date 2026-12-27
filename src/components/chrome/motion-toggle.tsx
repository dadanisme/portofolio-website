"use client";

import { useSyncExternalStore } from "react";

const KEY = "ramdan:motion";

const subscribe = (changed: () => void) => {
  window.addEventListener("stage:motion", changed);
  return () => window.removeEventListener("stage:motion", changed);
};
const read = () => document.documentElement.dataset.motion === "still";

/** Stops flicker, sway, marching and camera travel for people who want calm. */
export function MotionToggle() {
  const still = useSyncExternalStore(subscribe, read, () => false);

  const toggle = () => {
    const root = document.documentElement;
    if (still) delete root.dataset.motion;
    else root.dataset.motion = "still";
    try {
      localStorage.setItem(KEY, still ? "" : "still");
    } catch {}
    window.dispatchEvent(new Event("stage:motion"));
  };

  return (
    <button type="button" aria-pressed={still} onClick={toggle}>
      <svg viewBox="0 0 24 24" aria-hidden="true" fill="currentColor">
        {still ? (
          <path d="M7 4.5 19 12 7 19.5Z" />
        ) : (
          <path d="M6 4.5h4v15H6zM14 4.5h4v15h-4z" />
        )}
      </svg>
      <span>Hold still</span>
    </button>
  );
}
