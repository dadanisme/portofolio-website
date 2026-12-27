import data from "./atlas.json";

export interface AtlasPart {
  /** Pixel rectangle in the sheet. */
  r: number[];
  /** Local position of that rectangle's top-left corner, in puppet units. */
  o: number[];
}

export interface AtlasEntry {
  id: string;
  /** Sheet pixels per puppet unit. */
  s: number;
  w: number;
  h: number;
  order: string[];
  parts: Record<string, AtlasPart>;
  j: Record<string, number[]>;
  hit?: number[][];
}

const entries = data as unknown as Record<string, AtlasEntry>;

export function atlasEntry(id: string): AtlasEntry {
  const entry = entries[id];
  if (!entry) throw new Error(`Unknown puppet "${id}"`);
  return entry;
}

export const hasPuppet = (id: string) => id in entries;
