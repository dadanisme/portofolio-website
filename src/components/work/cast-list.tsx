import Link from "next/link";
import type { Work } from "@/content/work";

interface CastListProps {
  works: Work[];
  lead?: boolean;
}

/** Each project with the character that plays it. */
export function CastList({ works, lead }: CastListProps) {
  return (
    <ul className={lead ? "cast-list cast-lead" : "cast-list"}>
      {works.map(({ slug, name, puppet, kind, years, line }) => (
        <li key={slug}>
          <Link href={`/projects/${slug}`}>
            <span className="cast-mark" data-puppet={puppet} />
            <span>
              <span className="cast-name">{name}</span>
              <span className="cast-line">{line}</span>
              <span className="cast-kind">
                {kind}, {years}
              </span>
            </span>
          </Link>
        </li>
      ))}
    </ul>
  );
}
