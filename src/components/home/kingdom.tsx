import Link from "next/link";
import { Picture } from "@/components/media/picture";
import { workBySlug } from "@/content/work";
import { Turntable } from "./turntable";

export function Kingdom() {
  const work = workBySlug("kingdom");
  return (
    <section
      id="kingdom"
      className="realm"
      data-scene="kingdom"
      aria-labelledby="kingdom-title"
    >
      <div className="realm-hold">
        <div className="realm-still">
          <Picture slug="kingdom" name="great-tree" sizes="100vw" />
        </div>
        <Turntable>
          <div className="realm-words">
            <h2 id="kingdom-title">{work.name}</h2>
            <p>{work.front[0]}</p>
            <p>
              Nobody placed a block by hand. AI agents wrote the scripts that
              designed it, and the server built it by itself. What you see here
              is made from its real outer blocks.
            </p>
            <Link className="link" href="/projects/kingdom">
              See it from the ground
            </Link>
            <small>{work.note}</small>
          </div>
        </Turntable>
      </div>
    </section>
  );
}
