import type { Work } from "./types";

/** Ramdan's own smaller products. */
export const own: Work[] = [
  {
    slug: "open-captions",
    name: "Open Captions",
    puppet: "beo",
    kind: "Mac app",
    years: "2026",
    line: "Writes down whatever your Mac hears: your microphone, its own sound, or both.",
    front: [
      "A Mac app that turns sound into text with a name on every line, and floats the captions over whatever you are watching. There is no account and no server of mine in between. You bring your own key, or let the Mac do all the listening.",
    ],
    does: [
      "Listens to the microphone, the computer's sound, or both",
      "Labels the speakers",
      "Summarises a session and answers questions about it",
      "Learns the words you use, and exports to Markdown",
    ],
    behind: [
      "It takes the sound straight from the system and removes the echo itself, so your own loudspeaker is not written down twice.",
      "33 of its 42 commits have an AI co-author, and 42 dated notes in the repository explain the decisions.",
    ],
    facts: [
      ["My part", "Everything"],
      ["Made", "July to September 2026"],
      ["Built with", "SwiftUI, Core Audio, on-device speech models"],
    ],
    links: [
      {
        label: "Source code",
        href: "https://github.com/dadanisme/OpenCaptions",
      },
    ],
    media: [],
  },
  {
    slug: "fira",
    name: "Fira",
    puppet: "kuli",
    kind: "Work board",
    years: "2026",
    line: "A light stand-in for Jira and Confluence: one board, documents and an API.",
    front: [
      "A board for tasks and a place for documents, without the weight of the big office tools. Cards move at once, pages keep their history, and a script can do anything a person can.",
    ],
    does: [
      "Drag cards across a board",
      "Write documents that keep every version",
      "Invite people to a workspace with a role",
      "Give scripts and AI agents their own key to the API",
    ],
    behind: [
      "All of it was written with AI agents: each of the 39 commits has an AI co-author. A written specification came first, and it decides whenever the code and an opinion disagree.",
      "When an agent moves a card, the history shows both names: the agent, and the person it works for.",
    ],
    facts: [
      ["My part", "Everything"],
      ["Made", "October and November 2026"],
      ["Built with", "React, TypeScript, Firebase"],
    ],
    links: [
      { label: "Open Fira", href: "https://fira.muhammadramdan.com" },
      { label: "Source code", href: "https://github.com/dadanisme/fira" },
    ],
    media: ["main", "card", "doc", "dark"],
  },
  {
    slug: "braindump",
    name: "Brain Dump",
    puppet: "kepala",
    kind: "Web app",
    years: "2026",
    line: "Paste a messy thought, get back the idea, the to-dos and the key points.",
    front: [
      "I think out loud and in two languages. This app takes the mess, pasted or dictated, and sorts it into an idea, things to do and points worth keeping, in the language I used.",
    ],
    does: [
      "Splits a dump into three columns",
      "Files ideas under topics you can search",
      "Shows what every call to the AI costs",
      "Lets you pick the model",
    ],
    behind: [
      "It has no server of its own that talks to an AI. Your browser calls the model with your key, and the answer has to fit a strict form, so it never comes back as a wall of text.",
    ],
    facts: [
      ["My part", "Everything"],
      ["Made", "April to June 2026"],
      ["Built with", "React, Supabase, OpenRouter"],
    ],
    links: [
      {
        label: "Open Brain Dump",
        href: "https://braindump.muhammadramdan.com",
      },
      { label: "Source code", href: "https://github.com/dadanisme/braindump" },
    ],
    media: ["main", "note", "dark"],
  },
  {
    slug: "clamby",
    name: "Clamby",
    puppet: "busana",
    kind: "Startup, closed",
    years: "2025 to 2026",
    line: "An AI stylist that dressed you in clothes you already owned.",
    front: [
      "You took a picture of yourself, Clamby lifted the clothes out of it, and from then on it could suggest what to wear from your own wardrobe.",
    ],
    does: [
      "Cut each garment out of a photo and cleaned it up",
      "Kept a wardrobe",
      "Suggested outfits, with the weather in mind",
    ],
    behind: [
      "I founded it and led the technical side, then handed the team to my co-founder. Two incubators showed interest. We closed it in April 2026, after Google built the core of it into its own platform.",
    ],
    facts: [
      ["My part", "Founder and technical lead"],
      ["State", "Closed in April 2026"],
      ["Built with", "React Native, Hono, Supabase, Gemini"],
    ],
    links: [],
    media: [],
  },
];
