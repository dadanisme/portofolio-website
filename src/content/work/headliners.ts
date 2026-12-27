import type { Work } from "./types";

export const headliners: Work[] = [
  {
    slug: "ogmo",
    name: "Ogmo",
    puppet: "guru",
    kind: "Live captions for iPhone and Mac",
    years: "2025 to now",
    line: "Live captions that show who is talking, made for Deaf and hard-of-hearing people.",
    front: [
      "Ogmo writes down a conversation while it happens and puts a name on every line. It is made for Deaf and hard-of-hearing people, and it helps anyone who loses the thread in a lecture or a meeting.",
    ],
    does: [
      "Captions a room live, with a colour and a name for each speaker",
      "Translates while people are still talking",
      "Turns a session into a summary with action items",
      "Floats captions over any call or video on a Mac",
      "Shares the captions of an event with everyone who scans the code",
    ],
    behind: [
      "Ogmo is team work. I am its developer and partnership manager: I write most of the code, built the Mac app on my own and look after the relationship with Apple.",
      "We compared 14 speech recognition set-ups before we chose. Today the app can listen through a cloud engine, or keep everything on the device. AI agents work with me in the app, the Android version and the website.",
    ],
    facts: [
      ["My part", "Developer and partnership manager, in a team"],
      ["Released", "iPhone in November 2025, Mac in October 2026"],
      ["Built with", "SwiftUI, SwiftData, WhisperKit, Firebase"],
      ["Selected for", "Apple Entrepreneurship Catalyst Program"],
    ],
    links: [
      { label: "ogmo.app", href: "https://ogmo.app/en/" },
      {
        label: "Ogmo for iPhone",
        href: "https://apps.apple.com/app/id6755096384",
      },
      {
        label: "Ogmo for Mac",
        href: "https://apps.apple.com/app/id6787669995",
      },
    ],
    media: ["main", "translate", "summary", "library", "mac-live"],
  },
  {
    slug: "nouveau",
    name: "Nouveau",
    puppet: "celeng",
    kind: "Family finance app",
    years: "2026 to now",
    line: "A family money book in which everyone sees the same numbers.",
    front: [
      "Nouveau is a money book for a whole family. Everyone in it sees the same income and spending, so nobody has to ask where the month went. I built it for my own family first. Now it is on the App Store.",
    ],
    does: [
      "Shares one workspace with your partner or family",
      "Shows each month by day and by category, next to the month before",
      "Works without an account, with the data kept on the phone",
      "Reads a receipt and picks the category for you, in Premium",
    ],
    behind: [
      "One code base draws real SwiftUI controls on iPhone and Material controls on Android. Without an account, everything stays in a small database on the phone and moves to the cloud only after you sign in. The app asks before anything goes to an AI.",
      "I made it with AI agents from the first week: 201 of its 286 commits have an AI co-author. The code is public, so you can check.",
    ],
    facts: [
      ["My part", "Design, code and release"],
      ["Released", "App Store, December 2026"],
      ["Built with", "React Native, Expo, SwiftUI, Supabase"],
      ["Languages", "Indonesian and English"],
    ],
    links: [
      { label: "nouveau.my.id", href: "https://www.nouveau.my.id" },
      {
        label: "Nouveau on the App Store",
        href: "https://apps.apple.com/id/app/nouveau-family-finance/id6759812158",
      },
      { label: "Source code", href: "https://github.com/dadanisme/nouveau" },
    ],
    media: ["main", "insights", "workspace", "add"],
  },
  {
    slug: "titik-malam",
    name: "Titik Malam",
    puppet: "satria",
    kind: "Game",
    years: "December 2026 to now",
    line: "A 2D adventure game in which the whole world is drawn in batik.",
    front: [
      "A metroidvania in which the whole world is batik. Every area is drawn in a motif of its own: stars, rain, scales, clouds. You run, jump and fight your way through 133 rooms.",
    ],
    does: [
      "7 main areas and 133 rooms",
      "30 kinds of enemies and 11 bosses",
      "6 abilities that open up the map",
      "63 pieces of music",
    ],
    behind: [
      "The first commit is from the night of 25 December 2026. Two days later there were more than a hundred. I say what the game should be. AI agents write the code, and even the pictures and the music come out of scripts: there is not one recording in it.",
      "Not everything is ours: the engine is Godot, and the letters are Alegreya and Fondamento. A script plays the game in the clips. I have not finished it myself, so this page gives nothing of the story away.",
    ],
    facts: [
      ["My part", "Direction"],
      ["State", "Version 1.5, free for Mac and Windows"],
      ["Built with", "Godot 4.8, art and sound made by scripts"],
      ["Language", "Indonesian"],
    ],
    links: [],
    media: ["main", "star-rain", "lighthouse", "serpent", "rain", "title"],
  },
  {
    slug: "kingdom",
    name: "The kingdom",
    puppet: "kayon",
    kind: "Minecraft world",
    years: "December 2026",
    line: "A castle, a volcano and an island prison, designed in Python and built block by block.",
    front: [
      "A castle town under a giant tree, a volcano with a dragon in it and a prison on a rock, made for a private Minecraft server. The castle alone is about 1.6 million blocks, counting what lies underground.",
    ],
    does: [
      "An airship, a night market with a ferris wheel, and nine planets in the tree",
      "Clock faces that show the real time",
      "Prison guards that think for themselves",
      "Players from Java and Bedrock side by side",
    ],
    behind: [
      "Nobody placed a block by hand. I described the places, and AI agents wrote Python scripts that design every wall and roof. The server then put the blocks down by itself.",
      "The guards run on a mod of 2,817 lines of Java. They think 20 times a second, without an AI model. The model on this site is made from the outer blocks of the real world.",
    ],
    facts: [
      ["My part", "Direction"],
      ["Started", "25 December 2026"],
      ["Built with", "Python, Fabric, Java"],
      ["Volcano and prison", "About 945,000 and 218,000 blocks"],
    ],
    links: [],
    media: [
      "main",
      "airship",
      "great-tree",
      "volcano",
      "island-prison",
      "night-market",
    ],
    note: "Not an official Minecraft product. Not approved by or associated with Mojang or Microsoft.",
  },
];
