import type { Work } from "./types";

/** Work for clients and communities. */
export const clients: Work[] = [
  {
    slug: "acr-asia",
    name: "ACR Asia",
    puppet: "pinguin",
    kind: "Company website",
    years: "2023 to 2026",
    line: "The website of a company that builds cold rooms, in two languages.",
    front: [
      "Products, finished projects and articles for a refrigeration company, in Indonesian and English. The staff change everything themselves from a desk behind the site.",
    ],
    does: [
      "Browse products and projects by type",
      "Read everything in Indonesian or English",
      "Ask a question over WhatsApp",
    ],
    behind: [
      "A long job for one client: I have looked after this site since July 2023. The later rounds were done with AI agents.",
    ],
    facts: [
      ["My part", "Developer"],
      ["Built with", "Next.js, Firebase"],
    ],
    links: [{ label: "acr-asia.com", href: "https://www.acr-asia.com" }],
    media: ["main", "projects", "products", "phone"],
  },
  {
    slug: "lsk",
    name: "LSK Tata Rias",
    puppet: "siger",
    kind: "Website and tools",
    years: "2021 to 2026",
    line: "The body that certifies bridal make-up artists, with 340 examiners to keep track of.",
    front: [
      "A public website for a national certification body, and the tools behind it: a list of examiners, the test centres, the news and a way to check a certificate.",
    ],
    does: [
      "Find an examiner or a test centre",
      "Check whether a certificate is real",
      "Read news and download the curriculum",
    ],
    behind: [
      "I worked for them part-time for four years. The piece I like best nobody sees: a system that follows 340 examiners across Indonesia and sends each one the right assignment.",
    ],
    facts: [
      ["My part", "Web developer, part-time"],
      ["Built with", "Next.js, Sanity, Firebase"],
    ],
    links: [{ label: "lskpengantin.id", href: "https://www.lskpengantin.id" }],
    media: ["main", "features", "phone"],
  },
  {
    slug: "agavi",
    name: "AGAVI Institute",
    puppet: "cendekia",
    kind: "Online school",
    years: "2023",
    line: "Courses and live classes for people who work in the food industry.",
    front: [
      "An online school for the food industry: classes, bootcamps and workshops, some recorded and some live.",
    ],
    does: [
      "Browse and buy courses",
      "Join a class live",
      "Apply to teach",
    ],
    behind: [
      "I built the learning platform in 2023 with one other developer, and the website of the parent company after it.",
    ],
    facts: [
      ["My part", "Developer, in a team of two"],
      ["Built with", "Next.js, MySQL"],
    ],
    links: [
      { label: "institute.agavi.id", href: "https://institute.agavi.id" },
    ],
    media: ["main", "courses", "reasons", "phone"],
  },
  {
    slug: "desti-florist",
    name: "Desti Florist",
    puppet: "kembang",
    kind: "Shop website",
    years: "2025 to 2026",
    line: "A flower shop in Bandung that takes its orders over WhatsApp.",
    front: [
      "A catalogue for a flower shop in Bandung. You pick a flower board, a standing arrangement or a bouquet, and the order continues on WhatsApp, where the shop already talks to its customers.",
    ],
    does: [
      "Browse by occasion and type",
      "Order over WhatsApp",
      "Find the shop and its hours",
    ],
    behind: ["Built together with one other developer."],
    facts: [
      ["My part", "Developer, in a team of two"],
      ["Built with", "Next.js, Tailwind CSS"],
    ],
    links: [
      { label: "destiflorist.com", href: "https://www.destiflorist.com" },
    ],
    media: ["main", "phone"],
  },
];
