"use client";

import { useSyncExternalStore } from "react";

const subscribe = (changed: () => void) => {
  window.addEventListener("stage:change", changed);
  return () => window.removeEventListener("stage:change", changed);
};

const read = () => document.documentElement.dataset.stage === "on";

/** True once the theatre is drawing. False on the server and without WebGL. */
export const useStage = () =>
  useSyncExternalStore(subscribe, read, () => false);
