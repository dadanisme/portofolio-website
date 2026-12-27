"use client";

import { usePathname } from "next/navigation";
import { useEffect, useRef } from "react";
import type { Director } from "@/stage/director";

const announce = (state: "on" | "off") => {
  document.documentElement.dataset.stage = state;
  window.dispatchEvent(new Event("stage:change"));
};

/** Loads the theatre after the page is readable, then keeps it across pages. */
export function StageHost() {
  const canvas = useRef<HTMLCanvasElement>(null);
  const director = useRef<Director | null>(null);
  const pathname = usePathname();

  useEffect(() => {
    let cancelled = false;
    const root = document.documentElement;
    const calm = window.matchMedia("(prefers-reduced-motion: reduce)");
    const applyStill = () =>
      director.current?.setStill(
        calm.matches || root.dataset.motion === "still"
      );
    const open = async () => {
      if (root.dataset.stage === "off") return;
      const { Director } = await import("@/stage/director");
      if (cancelled || !canvas.current) return;
      const opened = await Director.open(canvas.current);
      if (cancelled) return opened?.close();
      if (!opened) return announce("off");
      director.current = opened;
      applyStill();
      await director.current.scan();
      if (!cancelled) announce("on");
    };
    const idle =
      window.requestIdleCallback ?? ((run: () => void) => setTimeout(run, 200));
    const handle = idle(() => void open(), { timeout: 1200 });
    calm.addEventListener("change", applyStill);
    window.addEventListener("stage:motion", applyStill);
    return () => {
      cancelled = true;
      window.cancelIdleCallback?.(handle as number);
      calm.removeEventListener("change", applyStill);
      window.removeEventListener("stage:motion", applyStill);
      director.current?.close();
      director.current = null;
    };
  }, []);

  useEffect(() => {
    void director.current?.scan();
  }, [pathname]);

  return <canvas ref={canvas} className="stage" aria-hidden="true" />;
}
