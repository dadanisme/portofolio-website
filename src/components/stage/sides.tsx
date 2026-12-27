"use client";

import Link from "next/link";
import { useEffect, useRef, useState, type ReactNode } from "react";
import { useStage } from "./use-stage";

interface SidesProps {
  /** Where the full story is, for browsers that cannot walk around the cloth. */
  href: string;
  title: ReactNode;
  front: ReactNode;
  back: ReactNode;
  children?: ReactNode;
}

/** Two faces of one story. The button walks the camera behind the cloth. */
export function Sides({ href, title, front, back, children }: SidesProps) {
  const box = useRef<HTMLDivElement>(null);
  const [behind, setBehind] = useState(false);
  const staged = useStage();

  useEffect(() => {
    const section = box.current?.closest<HTMLElement>("[data-scene]");
    if (!section) return;
    section.dataset.side = behind ? "back" : "front";
    window.dispatchEvent(new Event("stage:wake"));
    const left = () => setBehind(false);
    section.addEventListener("stage:left", left);
    return () => section.removeEventListener("stage:left", left);
  }, [behind]);

  return (
    <div className="sides" ref={box} data-read>
      {title}
      <div className="sides-text">
        <div className="sides-front">{front}</div>
        <div className="sides-back">{back}</div>
      </div>
      <div className="actions">
        {staged ? (
          <button
            type="button"
            className="button"
            onClick={() => setBehind(!behind)}
          >
            {behind ? "Back to the front" : "See how it was made"}
          </button>
        ) : (
          <Link className="button" href={href}>
            See how it was made
          </Link>
        )}
        {children}
      </div>
    </div>
  );
}
