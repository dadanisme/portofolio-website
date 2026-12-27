import { Picture } from "@/components/media/picture";
import { Still } from "@/components/media/still";
import { Sides } from "@/components/stage/sides";
import { workBySlug } from "@/content/work";

export function Nouveau() {
  const work = workBySlug("nouveau");
  return (
    <section
      id="nouveau"
      className="act act-nouveau"
      data-scene="nouveau"
      data-side="front"
      aria-labelledby="nouveau-title"
    >
      <div className="act-hold">
        <div className="act-words">
          <Sides
            href="/projects/nouveau#behind"
            title={<h2 id="nouveau-title">{work.name}</h2>}
            front={work.front.map((text) => (
              <p key={text}>{text}</p>
            ))}
            back={<p>{work.behind[1]}</p>}
          >
            <a className="link" href={work.links[1].href}>
              {work.links[1].label}
            </a>
          </Sides>
        </div>
        <div className="act-set">
          <div className="mark mark-boar" data-part="boar">
            <Still puppet="celeng" />
          </div>
          <div className="screens">
            <figure className="screen screen-phone">
              <Picture
                slug="nouveau"
                name="main"
                sizes="(min-width: 900px) 15rem, 44vw"
              />
            </figure>
            <figure className="screen screen-phone">
              <Picture
                slug="nouveau"
                name="insights"
                sizes="(min-width: 900px) 15rem, 44vw"
              />
            </figure>
          </div>
          <div className="mark mark-family" data-part="family">
            <Still puppet="keluarga" />
          </div>
        </div>
      </div>
    </section>
  );
}
