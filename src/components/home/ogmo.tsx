import { Picture } from "@/components/media/picture";
import { Still } from "@/components/media/still";
import { Sides } from "@/components/stage/sides";
import { workBySlug } from "@/content/work";

const CAPTIONS = [
  {
    who: "teacher",
    name: "Teacher",
    text: "Every hole in the leather is cut by hand. The light does the rest.",
  },
  {
    who: "student",
    name: "Student, signing",
    text: "How many holes are in one puppet?",
  },
  {
    who: "teacher",
    name: "Teacher",
    text: "Nobody has ever finished counting.",
  },
];

export function Ogmo() {
  const work = workBySlug("ogmo");
  return (
    <section
      id="ogmo"
      className="act act-ogmo"
      data-scene="ogmo"
      data-side="front"
      aria-labelledby="ogmo-title"
    >
      <div className="act-hold">
        <div className="act-words">
          <Sides
            href="/projects/ogmo#behind"
            title={<h2 id="ogmo-title">{work.name}</h2>}
            front={work.front.map((text) => (
              <p key={text}>{text}</p>
            ))}
            back={<p>{work.behind[0]}</p>}
          >
            <a className="link" href={work.links[0].href}>
              Visit {work.links[0].label}
            </a>
          </Sides>
        </div>
        <div className="act-set">
          <div className="mark mark-teacher" data-part="teacher">
            <Still puppet="guru" />
          </div>
          <figure className="screen screen-phone">
            <Picture
              slug="ogmo"
              name="main"
              sizes="(min-width: 900px) 18rem, 60vw"
            />
          </figure>
          <div className="act-side">
            <figure className="captions" data-read>
              <ol data-part="captions">
                {CAPTIONS.map(({ who, name, text }) => (
                  <li key={text} data-who={who}>
                    <b>{name}</b>
                    <span data-part="line">{text}</span>
                  </li>
                ))}
              </ol>
            </figure>
            <div className="mark mark-student" data-part="student">
              <Still puppet="siswa" />
            </div>
          </div>
        </div>
      </div>
    </section>
  );
}
