import { site } from "./site";
import type { Work } from "./work";

const PERSON = `${site.url}/#ramdan`;
const context = "https://schema.org";

const person = {
  "@type": "Person",
  "@id": PERSON,
  name: site.fullName,
  alternateName: [site.altName, site.brand],
  url: site.url,
  email: `mailto:${site.email}`,
  jobTitle: "Software engineer",
  nationality: "Indonesian",
  sameAs: Object.values(site.links),
};

export const homeSchema = {
  "@context": context,
  "@graph": [
    person,
    {
      "@type": "WebSite",
      "@id": `${site.url}/#site`,
      url: site.url,
      name: site.brand,
      description: site.description,
      inLanguage: "en",
      author: { "@id": PERSON },
    },
  ],
};

export const profileSchema = {
  "@context": context,
  "@type": "ProfilePage",
  url: `${site.url}/programme`,
  mainEntity: person,
};

const KINDS: Record<string, string> = {
  ogmo: "MobileApplication",
  nouveau: "MobileApplication",
  "titik-malam": "VideoGame",
  "open-captions": "SoftwareApplication",
  fira: "WebApplication",
  braindump: "WebApplication",
};

export function workSchema(work: Work) {
  const url = `${site.url}/projects/${work.slug}`;
  const crumb = (position: number, name: string, item: string) => ({
    "@type": "ListItem",
    position,
    name,
    item,
  });
  return {
    "@context": context,
    "@graph": [
      {
        "@type": KINDS[work.slug] ?? "CreativeWork",
        name: work.name,
        description: work.line,
        url,
        image: `${site.url}/share/${work.slug}.jpg`,
        contributor: { "@type": "Person", "@id": PERSON, name: site.fullName },
      },
      {
        "@type": "BreadcrumbList",
        itemListElement: [
          crumb(1, "Work", `${site.url}/projects`),
          crumb(2, work.name, url),
        ],
      },
    ],
  };
}
