import type { Puppet } from "./puppet";

interface Extent {
  top: number;
  /** The sole of the feet, or the tip of the rod. */
  foot: number;
  width: number;
}

/** Size of a figure's body in its own units. */
export function extent({ entry }: Puppet): Extent {
  const body = entry.parts.body ?? Object.values(entry.parts)[0];
  const top = body.o[1];
  const [, , width, height] = body.r;
  return { top, foot: top + height / entry.s, width: width / entry.s };
}
