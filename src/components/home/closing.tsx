import { Still } from "@/components/media/still";
import { site } from "@/content/site";

const LINKS = [
  { label: "LinkedIn", href: site.links.linkedin },
  { label: "GitHub", href: site.links.github },
  { label: "Instagram", href: site.links.instagram },
];

export function Closing() {
  return (
    <section
      id="contact"
      className="closing"
      data-scene="closing"
      aria-labelledby="contact-title"
    >
      <div className="closing-tree" data-part="tree">
        <Still puppet="kayon" />
      </div>
      <div className="closing-words" data-read>
        <h2 id="contact-title">It is morning. Shall we talk?</h2>
        <p>
          The tree goes back to the middle of the cloth, and the show is over.
          If you have a story that needs a stage, write to me.
        </p>
        <p className="actions">
          <a className="button" href={`mailto:${site.email}`}>
            {site.email}
          </a>
        </p>
        <ul className="closing-links">
          {LINKS.map(({ label, href }) => (
            <li key={href}>
              <a className="link" href={href} rel="me">
                {label}
              </a>
            </li>
          ))}
        </ul>
      </div>
    </section>
  );
}
