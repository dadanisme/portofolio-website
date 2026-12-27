import type { Work } from "@/content/work";

const TITLES: Record<string, string> = {
  "titik-malam": "What is in it",
  kingdom: "What stands there",
  clamby: "What it did",
};

export function WorkDoes({ work }: { work: Work }) {
  return (
    <section className="does" aria-labelledby="does-title" data-read>
      <h2 id="does-title">{TITLES[work.slug] ?? "What it does"}</h2>
      <ul>
        {work.does.map((line) => (
          <li key={line}>{line}</li>
        ))}
      </ul>
    </section>
  );
}
