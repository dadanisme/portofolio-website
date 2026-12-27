import Link from "next/link";
import { Still } from "@/components/media/still";
import { row } from "@/content/work";

export function Row() {
  return (
    <section
      id="row"
      className="row"
      data-scene="row"
      aria-labelledby="row-title"
    >
      <div className="row-words" data-read>
        <h2 id="row-title">The rest of the cast</h2>
        <p>
          On both sides of the cloth the other puppets wait, planted in a row.
          Twelve more projects, each with its own character.
        </p>
      </div>
      <ul className="row-cast">
        {row.map(({ slug, name, puppet, line }) => (
          <li key={slug}>
            <Link href={`/projects/${slug}`}>
              <span className="row-mark" data-puppet={puppet}>
                <Still puppet={puppet} />
              </span>
              <span className="row-name">{name}</span>
              <span className="row-line">{line}</span>
            </Link>
          </li>
        ))}
      </ul>
    </section>
  );
}
