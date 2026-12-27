import type { Take } from "@/components/media/reel";
import { media } from "./media";

const take = (label: string, name: string, small?: string): Take => {
  const clip = media("titik-malam", name);
  const poster = media("titik-malam", clip.poster ?? "poster-reel");
  return {
    label,
    clip,
    poster: `${poster.src}-1280.webp`,
    small: small && media("titik-malam", small).files?.[0],
  };
};

export const takes: Take[] = [
  take("A bit of everything", "reel", "reel-phone"),
  take("Falling stars", "clip-stars"),
  take("Clouds", "clip-clouds"),
  take("Rain", "clip-drizzle"),
  take("Coils", "clip-coils"),
  take("Colour", "clip-colour"),
];
