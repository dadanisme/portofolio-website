import type { Work } from "./types";

export const more: Work[] = [
  {
    slug: "wedding-invitations",
    name: "Wedding invitations",
    puppet: "pengantin",
    kind: "Digital invitations",
    years: "2026",
    line: "Wedding invitations on the web, with a personal link for every guest.",
    front: [
      "In Indonesia a wedding invitation is often a small website. Mine open with a cover that greets each guest by name, with music, falling petals and a place to leave a wish.",
    ],
    does: [
      "Greet every guest by name",
      "Answer the invitation and leave a wish",
      "Notice when a personal link was passed on",
    ],
    behind: [
      "The guest list has its own small office behind the page. The names in these pictures are placeholders, because a wedding belongs to the couple.",
    ],
    facts: [
      ["My part", "Design and code"],
      ["Built with", "Next.js, Firebase"],
    ],
    links: [],
    media: ["main", "verse", "phone"],
  },
  {
    slug: "motion",
    name: "Motion the Agency",
    puppet: "kuda",
    kind: "Agency website",
    years: "2026",
    line: "My part in rebuilding the website of a motion design agency.",
    front: [
      "The agency makes product videos and brand work for software companies. I was one of the people who rebuilt its website in October 2026.",
    ],
    does: ["Browse services and cases", "Read the blog", "Book a call"],
    behind: [
      "I am a contributor here. The design, the brand and the site belong to the agency. Nearly all of my commits were made with an AI agent.",
    ],
    facts: [
      ["My part", "Contributor"],
      ["Built with", "Astro, Sanity"],
    ],
    links: [
      { label: "motiontheagency.com", href: "https://www.motiontheagency.com" },
    ],
    media: ["main", "teams", "stories"],
  },
  {
    slug: "teuas",
    name: "IKA TEUAS",
    puppet: "menara",
    kind: "Alumni website",
    years: "2025",
    line: "A meeting place for the electrical engineers of my old university.",
    front: [
      "The alumni association of electrical engineering at Universitas Pendidikan Indonesia, which is where I studied. Graduates find each other here, and students find jobs and scholarships.",
    ],
    does: [
      "Join the association",
      "Look up alumni",
      "Read news and events",
      "Find jobs and scholarships",
    ],
    behind: ["I am its main developer, with help from others."],
    facts: [
      ["My part", "Main developer"],
      ["Built with", "Next.js, Express, MariaDB"],
    ],
    links: [{ label: "teuas.com", href: "https://www.teuas.com" }],
    media: ["main", "focus", "news", "phone"],
  },
  {
    slug: "drone-dashboard",
    name: "Drone dashboard",
    puppet: "burungbesi",
    kind: "Control room",
    years: "2021 to 2022",
    line: "A control room for drones that inspect phone towers.",
    front: [
      "A drone flies around a phone tower so that nobody has to climb it. This is the screen on the ground: the sites, the reports and the drone itself.",
    ],
    does: [
      "List the towers and their reports",
      "Follow and steer the drone live",
      "Manage who may do what",
    ],
    behind: [
      "I made the front end, next to a back-end developer and a designer. The drone and the AI on board were the work of others.",
    ],
    facts: [
      ["My part", "Front-end developer, freelance"],
      ["Built with", "React, Next.js"],
    ],
    links: [],
    media: [],
  },
];
