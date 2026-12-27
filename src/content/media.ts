import data from "./media.json";

export interface Media {
  kind: "phone" | "desktop" | "detail" | "clip" | "poster";
  w: number;
  h: number;
  widths: number[];
  alt: string;
  src: string;
  files?: string[];
  poster?: string;
  audio?: boolean;
}

const library = data as Record<string, Record<string, Media>>;

export function media(slug: string, name: string): Media {
  const found = library[slug]?.[name];
  if (!found) throw new Error(`No media "${name}" for "${slug}"`);
  return found;
}

export const mediaNames = (slug: string) => Object.keys(library[slug] ?? {});

export const srcSet = ({ src, widths }: Media, type: "avif" | "webp") =>
  widths.map((w) => `${src}-${w}.${type} ${w}w`).join(", ");
