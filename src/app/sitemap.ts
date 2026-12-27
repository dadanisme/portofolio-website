import type { MetadataRoute } from "next";
import { site } from "@/content/site";
import { allWork } from "@/content/work";

const UPDATED = "2026-12-27";

export default function sitemap(): MetadataRoute.Sitemap {
  const page = (path: string, priority: number) => ({
    url: `${site.url}${path}`,
    lastModified: UPDATED,
    priority,
  });
  return [
    page("", 1),
    page("/projects", 0.8),
    page("/programme", 0.8),
    ...allWork.map(({ slug }) => page(`/projects/${slug}`, 0.6)),
  ];
}
