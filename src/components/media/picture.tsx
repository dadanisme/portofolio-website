import { media, srcSet } from "@/content/media";

interface PictureProps {
  slug: string;
  name: string;
  /** Rendered width, as in the sizes attribute. */
  sizes: string;
  eager?: boolean;
  /** Overrides the description, or empties it when the text says it already. */
  alt?: string;
}

export function Picture({ slug, name, sizes, eager, alt }: PictureProps) {
  const item = media(slug, name);
  const largest = item.widths[item.widths.length - 1];
  return (
    <picture>
      <source type="image/avif" srcSet={srcSet(item, "avif")} sizes={sizes} />
      {/* eslint-disable-next-line @next/next/no-img-element -- sizes are pre-rendered */}
      <img
        src={`${item.src}-${largest}.webp`}
        srcSet={srcSet(item, "webp")}
        sizes={sizes}
        width={item.w}
        height={item.h}
        alt={alt ?? item.alt}
        loading={eager ? "eager" : "lazy"}
        decoding="async"
      />
    </picture>
  );
}
