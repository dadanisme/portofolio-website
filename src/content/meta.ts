import type { Metadata } from "next";
import { site } from "./site";

interface Page {
  title: string;
  description: string;
  path: string;
  /** Name of the picture in public/share. */
  share: string;
  /** What the picture shows. */
  alt: string;
}

/** Everything a page needs for search results and shared links. */
export function pageMeta({ title, description, path, share, alt }: Page) {
  const images = [
    { url: `/share/${share}.jpg`, width: 1200, height: 630, alt },
  ];
  return {
    title,
    description,
    alternates: { canonical: path },
    openGraph: {
      type: "website",
      locale: "en_US",
      siteName: site.brand,
      title,
      description,
      url: path,
      images,
    },
    twitter: { card: "summary_large_image", title, description, images },
  } satisfies Metadata;
}
