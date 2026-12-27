"use client";

import { useRef, useState, type PointerEvent, type ReactNode } from "react";
import { useStage } from "@/components/stage/use-stage";

const LIMIT = 40;

/** Turns the model: drag sideways, or use the slider. */
export function Turntable({ children }: { children: ReactNode }) {
  const area = useRef<HTMLDivElement>(null);
  const drag = useRef<{ x: number; from: number } | null>(null);
  const [angle, setAngle] = useState(0);
  const staged = useStage();

  const turn = (value: number) => {
    const next = Math.round(Math.min(LIMIT, Math.max(-LIMIT, value)));
    setAngle(next);
    const section = area.current?.closest<HTMLElement>("[data-scene]");
    if (section) section.dataset.yaw = String((next * Math.PI) / 180);
    window.dispatchEvent(new Event("stage:wake"));
  };

  const down = (event: PointerEvent<HTMLDivElement>) => {
    if (event.button) return;
    drag.current = { x: event.clientX, from: angle };
    event.currentTarget.setPointerCapture(event.pointerId);
  };
  const move = (event: PointerEvent<HTMLDivElement>) => {
    const start = drag.current;
    if (!start) return;
    const width = event.currentTarget.clientWidth || 1;
    turn(start.from + ((event.clientX - start.x) / width) * 90);
  };
  const up = () => (drag.current = null);

  return (
    <div className="turntable" ref={area}>
      <div
        className="turntable-area"
        onPointerDown={down}
        onPointerMove={move}
        onPointerUp={up}
        onPointerCancel={up}
      />
      {children}
      {staged && (
        <label className="turntable-dial">
          <span>Turn the islands</span>
          <input
            type="range"
            min={-LIMIT}
            max={LIMIT}
            value={angle}
            onChange={(event) => turn(Number(event.target.value))}
          />
        </label>
      )}
    </div>
  );
}
