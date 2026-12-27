"use client";

import {
  useCallback,
  useEffect,
  useRef,
  useState,
  type MouseEvent,
} from "react";
import { Still } from "@/components/media/still";
import { useStage } from "@/components/stage/use-stage";
import type { BattleState } from "@/stage/battle/kinds";
import { BattleBoard } from "./battle-board";

const SILENT: BattleState = {
  phase: "idle",
  foe: "",
  says: "",
  lives: 0,
  full: 0,
  petals: 5,
  beaten: 0,
  seconds: 0,
};

const atBody = () => document.activeElement === document.body;

/** The minigame. The stage draws it; this keeps the words and the buttons. */
export function Battle() {
  const root = useRef<HTMLElement>(null);
  const button = useRef<HTMLButtonElement>(null);
  const played = useRef(false);
  const [state, setState] = useState(SILENT);
  const staged = useStage();
  const playing = state.phase !== "idle";

  useEffect(() => {
    const section = root.current;
    const hear = (event: Event) =>
      setState((event as CustomEvent<BattleState>).detail);
    section?.addEventListener("battle:state", hear);
    return () => section?.removeEventListener("battle:state", hear);
  }, []);

  /** Whoever leaves the stage finds the button that brought them there. */
  useEffect(() => {
    const here = root.current?.contains(document.activeElement);
    if (played.current && !playing && (here || atBody()))
      button.current?.focus({ preventScroll: true });
    played.current = playing;
  }, [playing]);

  const send = useCallback((name: "battle:start" | "battle:stop") => {
    root.current?.dispatchEvent(new Event(name));
    window.dispatchEvent(new Event("stage:wake"));
  }, []);

  const start = (event: MouseEvent) => {
    const section = root.current;
    if (!section) return;
    // A click from the keyboard has no count. Only then the ring is of use.
    section.dataset.by = event.detail ? "pointer" : "keys";
    section.scrollIntoView({ block: "start" });
    section.focus({ preventScroll: true });
    send("battle:start");
  };

  return (
    <section
      id="battle"
      ref={root}
      tabIndex={-1}
      className="battle"
      data-scene="battle"
      data-phase={state.phase}
      aria-labelledby="battle-title"
      onKeyDown={(event) => event.key === "Escape" && send("battle:stop")}
    >
      <div className="battle-words" data-read>
        <h2 id="battle-title">Perang Kembang</h2>
        <p>
          Around midnight a knight meets the ogres of the forest. The scene is
          called the flower battle. Tonight the ogres are bugs, and the hand
          that moves the knight can be yours.
        </p>
        {staged && !playing && (
          <button ref={button} type="button" className="button" onClick={start}>
            Take the knight
          </button>
        )}
        {!staged && (
          <p className="quiet">
            The fight itself needs a browser that can draw 3D graphics.
          </p>
        )}
      </div>
      <div className="battle-stills">
        <div>
          <Still puppet="ksatria" />
        </div>
        <div className="battle-rival">
          <Still puppet="cakil" />
        </div>
      </div>
      {playing && (
        <BattleBoard
          state={state}
          onAgain={start}
          onLeave={() => send("battle:stop")}
        />
      )}
    </section>
  );
}
