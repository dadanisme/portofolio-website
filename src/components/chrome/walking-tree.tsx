"use client";

import { useEffect, useRef } from "react";

/** A small tree of life that walks along the trunk as the night goes on. */
export function WalkingTree() {
  const tree = useRef<SVGSVGElement>(null);

  useEffect(() => {
    let request = 0;
    const place = () => {
      request = 0;
      const { scrollHeight } = document.documentElement;
      const walked = window.scrollY / Math.max(1, scrollHeight - innerHeight);
      tree.current?.style.setProperty("--walked", walked.toFixed(4));
    };
    const ask = () => {
      request ||= requestAnimationFrame(place);
    };
    ask();
    window.addEventListener("scroll", ask, { passive: true });
    window.addEventListener("resize", ask, { passive: true });
    return () => {
      cancelAnimationFrame(request);
      window.removeEventListener("scroll", ask);
      window.removeEventListener("resize", ask);
    };
  }, []);

  return (
    <svg
      ref={tree}
      className="debog-tree"
      viewBox="0 0 20 36"
      aria-hidden="true"
    >
      <path d="M10 1C12 8 19 14 19 22c0 5-3 6-3 9l1 4H3l1-4c0-3-3-4-3-9C1 14 8 8 10 1Z" />
    </svg>
  );
}
