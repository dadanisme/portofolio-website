import type { Metadata } from "next";
import Link from "next/link";
import { Still } from "@/components/media/still";

export const metadata: Metadata = {
  title: "Not in the troupe",
  robots: { index: false },
};

export default function NotFound() {
  return (
    <section className="lost" data-scene="figure">
      <div className="lost-words" data-read>
        <h1>No puppet by that name</h1>
        <p>
          This address leads to an empty spot in the puppet chest. The page may
          have moved when the theatre was rebuilt.
        </p>
        <p className="actions">
          <Link className="button" href="/">
            Back to the show
          </Link>
          <Link className="link" href="/projects">
            See all projects
          </Link>
        </p>
      </div>
      <div
        className="lost-figure mark"
        data-part="figure"
        data-puppet="gembrot"
      >
        <Still puppet="gembrot" />
      </div>
    </section>
  );
}
