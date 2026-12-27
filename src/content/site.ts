export const site = {
  url: "https://www.muhammadramdan.com",
  brand: "Ramdan",
  fullName: "Muhammad Ramdan",
  altName: "Muhamad Ramdan",
  title: "Ramdan, software engineer from Indonesia",
  description:
    "Muhammad Ramdan builds apps, games and small worlds with a troupe of AI agents. His work, staged as one night of Javanese shadow theatre.",
  email: "contact@muhammadramdan.com",
  links: {
    linkedin: "https://www.linkedin.com/in/dadanisme/",
    github: "https://github.com/dadanisme",
    instagram: "https://www.instagram.com/dadanis.me/",
  },
} as const;

/** The agents by role, counted in OpenBot on 27 December 2026. */
export const troupe = [
  { id: "lead", count: 8, name: "leads", does: "split the work" },
  { id: "builder", count: 17, name: "builders", does: "write the code" },
  { id: "reviewer", count: 4, name: "reviewers", does: "read every change" },
  { id: "tester", count: 3, name: "testers", does: "try to break it" },
  { id: "designer", count: 3, name: "designers", does: "draw and model" },
  { id: "editor", count: 3, name: "film editors", does: "cut the videos" },
  { id: "sound", count: 1, name: "sound editor", does: "mixes the sound" },
  { id: "researcher", count: 7, name: "researchers", does: "look things up" },
  { id: "growth", count: 4, name: "promoters", does: "find the audience" },
  { id: "keeper", count: 12, name: "keepers", does: "mind the paperwork" },
] as const;

export type Role = (typeof troupe)[number]["id"];

export const troupeSize = troupe.reduce((sum, { count }) => sum + count, 0);
