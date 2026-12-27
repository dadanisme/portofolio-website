import Link from "next/link";
import { posts } from "@/content/career";

export function Career() {
  return (
    <section id="career" className="career" aria-labelledby="career-title">
      <div className="career-words">
        <h2 id="career-title">Where I have played</h2>
        <p>
          Eight years of building software, for other people and for myself.
        </p>
        <Link className="button" href="/programme">
          Read the full programme
        </Link>
      </div>
      <ol className="lontar">
        {posts
          .filter(({ line }) => line)
          .map(({ where, role, when, line }) => (
            <li key={where}>
              <h3>{where}</h3>
              <p>
                {role}. {line}
              </p>
              <p className="lontar-when">{when}</p>
            </li>
          ))}
      </ol>
    </section>
  );
}
