export interface Post {
  where: string;
  role: string;
  place?: string;
  when: string;
  /** One line for the home page. */
  line: string;
  /** Bullets for the programme. */
  notes: string[];
}

/** Newest first. The home page shows the posts with a line, up to `strips`. */
export const posts: Post[] = [
  {
    where: "Kolabaja",
    role: "Mentor",
    when: "Dec 2026 to Mar 2027",
    line: "Tries out new AI tools and teaches what holds up.",
    notes: [
      "Tests new AI tools and ways of working, and turns the results into weekly sessions.",
    ],
  },
  {
    where: "Stockifi",
    role: "Software engineering team lead",
    place: "Oslo, remote",
    when: "Jan 2023 to now",
    line: "Joined as a React developer, now leads a team of five.",
    notes: [
      "Team lead since September 2025: five engineers in several countries, reporting to the CEO on roadmap and delivery.",
      "Introduced AI-assisted development and set the team's practice for writing and reviewing code with agents.",
      "Developer from January 2023: a TypeScript platform with more than 300 users and millions of records, over 50 cloud functions, 8 systems that read documents and 25 bots that collect data.",
      "Reviewed about 240 pull requests in one year.",
    ],
  },
  {
    where: "Ogmo",
    role: "Developer and partnership manager",
    place: "Remote",
    when: "Sep 2025 to now",
    line: "Live captions for Deaf and hard-of-hearing people.",
    notes: [
      "Builds the iPhone app with the team and built the Mac app alone.",
      "Compared 14 speech recognition set-ups, on the device and in the cloud.",
      "Looks after partnerships and the relationship with Apple. Ogmo was selected for the Apple Entrepreneurship Catalyst Program.",
    ],
  },
  {
    where: "Clamby",
    role: "Founder and technical lead",
    place: "Remote",
    when: "Sep 2025 to Apr 2026",
    line: "An AI stylist for the clothes you already own. Closed.",
    notes: [
      "Founded the company and built the app: React Native, Hono, Supabase and Gemini.",
      "Drew interest from two incubators. Closed after a Google feature covered the core of the product.",
    ],
  },
  {
    where: "Kreasof AI",
    role: "Co-founder and lead software engineer",
    place: "Jakarta, remote",
    when: "Jan to Dec 2025",
    line: "Research on Indonesian language models.",
    notes: ["Applied research on language and computer vision for real products."],
  },
  {
    where: "Apple Developer Academy @BINUS",
    role: "Academy learner",
    place: "Bali",
    when: "Feb to Dec 2025",
    line: "Led teams on six iPhone apps.",
    notes: [
      "Six iPhone apps as team lead, in SwiftUI and UIKit.",
      "Ran 8 coding sessions on Swift for fellow learners.",
    ],
  },
  {
    where: "Freelance",
    role: "Software engineer",
    place: "Remote",
    when: "Feb 2023 to now",
    line: "Eleven client projects, all through people I know.",
    notes: [
      "11 client projects through direct contacts: learning platforms, company websites, a travel platform.",
    ],
  },
  {
    where: "LSK Tata Rias Pengantin",
    role: "Web developer, part-time",
    place: "Jakarta, remote",
    when: "Sep 2021 to Sep 2025",
    line: "Website and tools for a certification body.",
    notes: [
      "Launched the website and brought it to the top of Google for its field.",
      "Built the system that follows 340 examiners and sends them their assignments.",
    ],
  },
  {
    where: "Abbauf Mulia Konsultan Teknologi",
    role: "Technical lead, front end (internship)",
    place: "Depok, remote",
    when: "Aug to Dec 2022",
    line: "",
    notes: ["Led a front-end team of ten on map dashboards."],
  },
  {
    where: "Braga Technologies",
    role: "Front-end developer, part-time",
    place: "Bandung, remote",
    when: "Jul to Dec 2022",
    line: "",
    notes: [
      "Three map projects with Mapbox and React, and a job platform for West Java.",
    ],
  },
  {
    where: "Amanah Pratama",
    role: "Front-end developer, freelance",
    place: "Jakarta, remote",
    when: "Oct 2021 to Nov 2022",
    line: "",
    notes: ["The control room for a drone that inspects phone towers."],
  },
];

export const education = {
  where: "Universitas Pendidikan Indonesia, Bandung",
  what: "Bachelor of Electrical Engineering, GPA 3.57 of 4.00",
  when: "2019 to 2024",
};

export const skills: [string, string][] = [
  [
    "Languages and frameworks",
    "TypeScript, JavaScript, Python, Swift, React, Next.js, React Native, SwiftUI, UIKit, Node.js, Hono, Tailwind CSS",
  ],
  [
    "AI",
    "Claude Code, agent orchestration, Gemini, Vertex AI, speech recognition, speaker diarization, WhisperKit, computer vision, OCR",
  ],
  [
    "Cloud and data",
    "Google Cloud, Firebase, Supabase, BigQuery, Cloud Run, Docker, Playwright",
  ],
];
