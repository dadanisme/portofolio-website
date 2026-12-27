import Link from "next/link";
import { Reel } from "@/components/media/reel";
import { takes } from "@/content/takes";
import { workBySlug } from "@/content/work";

export function TitikMalam() {
  const work = workBySlug("titik-malam");
  return (
    <section
      id="titik-malam"
      className="dye"
      data-scene="dye"
      aria-labelledby="titik-title"
    >
      <div className="dye-hold">
        <div className="dye-words" data-read>
          <h2 id="titik-title">{work.name}</h2>
          <p>{work.front[0]}</p>
          <p>
            A script draws every picture and plays every note. The first commit
            is from the night of 25 December 2026, and I have not finished
            playing it myself.
          </p>
          <ul className="tally">
            {work.does.map((line) => (
              <li key={line}>{line}</li>
            ))}
          </ul>
          <p className="actions">
            <Link className="button" href="/projects/titik-malam#play">
              Get the game
            </Link>
            <Link className="link" href="/projects/titik-malam">
              More about it
            </Link>
          </p>
        </div>
        <Reel takes={takes} name={work.name} />
      </div>
    </section>
  );
}
