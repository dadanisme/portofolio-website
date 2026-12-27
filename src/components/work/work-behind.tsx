import Link from "next/link";
import type { Work } from "@/content/work";

/** How it was made. The camera has walked behind the cloth by now. */
export function WorkBehind({ work, next }: { work: Work; next: Work }) {
  return (
    <section id="behind" className="made" aria-labelledby="behind-title">
      <div className="made-words" data-part="behind">
        <h2 id="behind-title">Behind the cloth</h2>
        {work.behind.map((text) => (
          <p key={text}>{text}</p>
        ))}
        <dl>
          {work.facts.map(([label, value]) => (
            <div key={label}>
              <dt>{label}</dt>
              <dd>{value}</dd>
            </div>
          ))}
        </dl>
        {work.note && <p className="made-note">{work.note}</p>}
        <p className="made-next">
          Next on the cloth:{" "}
          <Link className="link" href={`/projects/${next.slug}`}>
            {next.name}
          </Link>
        </p>
        <p>
          <Link className="link" href="/projects">
            All projects
          </Link>
        </p>
      </div>
    </section>
  );
}
