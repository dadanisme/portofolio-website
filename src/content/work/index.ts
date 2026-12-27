import { clients as companies } from "./clients";
import { headliners } from "./headliners";
import { more } from "./more";
import { own } from "./own";
import type { Work } from "./types";

export type { Work, WorkLink } from "./types";
export { headliners, own };

/** Work for clients and communities. */
export const clients: Work[] = [...companies, ...more];

/** The twelve that stand planted in a row beside the main acts. */
export const row: Work[] = [...own, ...clients];

export const allWork: Work[] = [...headliners, ...row];

export const findWork = (slug: string) =>
  allWork.find((work) => work.slug === slug);

export function workBySlug(slug: string): Work {
  const work = findWork(slug);
  if (!work) throw new Error(`No work called "${slug}"`);
  return work;
}

/** Folder in media.json, where one project has a shorter name. */
export const mediaFolder = (slug: string) =>
  slug === "wedding-invitations" ? "wedding" : slug;
