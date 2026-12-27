"use client";

import type { MouseEvent } from "react";

/** Leads behind the cloth and wakes the orchestra, as at a real show. */
export function StartShow() {
  const begin = ({ metaKey, ctrlKey, shiftKey }: MouseEvent) => {
    const otherTab = metaKey || ctrlKey || shiftKey;
    if (!otherTab) window.dispatchEvent(new Event("sound:start"));
  };

  return (
    <a className="button" href="#behind" onClick={begin}>
      Start the show<span className="sr-only"> with music</span>
    </a>
  );
}
