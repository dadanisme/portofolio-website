import { Still } from "@/components/media/still";
import type { Work } from "@/content/work";

/** What people see: the character, the name and the story in front. */
export function WorkFront({ work }: { work: Work }) {
  const { name, kind, years, front, links, puppet } = work;
  return (
    <header className="work-front">
      <div className="work-title" data-read>
        <h1>{name}</h1>
        <p>
          {kind}. {years}.
        </p>
      </div>
      <div className="work-figure mark" data-part="figure" data-puppet={puppet}>
        <Still puppet={puppet} />
      </div>
      <div className="work-words" data-read>
        {front.map((text) => (
          <p key={text}>{text}</p>
        ))}
        {links.length > 0 && (
          <p className="actions">
            {links.map(({ label, href }, i) => (
              <a key={href} className={i ? "link" : "button"} href={href}>
                {label}
              </a>
            ))}
          </p>
        )}
      </div>
    </header>
  );
}
