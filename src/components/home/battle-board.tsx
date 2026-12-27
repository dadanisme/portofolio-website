import type { MouseEvent } from "react";
import { BILL, PETALS, type BattleState } from "@/stage/battle/kinds";

interface BoardProps {
  state: BattleState;
  onAgain: (event: MouseEvent) => void;
  onLeave: () => void;
}

const dots = (full: number, left: number) =>
  Array.from({ length: full }, (_, i) => (
    <i key={i} data-left={i < left ? "yes" : "no"} />
  ));

/** What the player needs to know: petals left, who is on stage, how it ended. */
export function BattleBoard({ state, onAgain, onLeave }: BoardProps) {
  const { phase, foe, says, lives, full, petals, seconds } = state;
  const over = phase === "won" || phase === "lost";
  return (
    <>
      <div className="battle-bar">
        <p className="petals" aria-label={`${petals} of ${PETALS} petals left`}>
          {dots(PETALS, petals)}
        </p>
        <button type="button" className="button button-small" onClick={onLeave}>
          Leave the stage
        </button>
      </div>
      <div className="battle-foe" role="status">
        {phase === "play" && !foe && (
          <p>
            Swing the dagger with your mouse or finger. On a keyboard: arrow
            keys to step, space to strike.
          </p>
        )}
        {phase === "play" && foe && (
          <>
            <h3>{foe}</h3>
            <p>{says}</p>
            <p className="petals" aria-label={`${lives} of ${full} hits to go`}>
              {dots(full, lives)}
            </p>
          </>
        )}
        {phase === "won" && (
          <>
            <h3>All quiet</h3>
            <p>
              {BILL.length} bugs fixed in {seconds} seconds. They will be back
              tomorrow night.
            </p>
          </>
        )}
        {phase === "lost" && (
          <>
            <h3>The knight needs a rest</h3>
            <p>Strike while the ogre is still raising his arm.</p>
          </>
        )}
        {over && (
          <button type="button" className="button" onClick={onAgain}>
            Fight again
          </button>
        )}
      </div>
    </>
  );
}
