import { troupeSize } from "@/content/site";
import { Troupe } from "./troupe";

/** The walk around the cloth. The stage reads the section's scroll position. */
export function Behind() {
  return (
    <section
      id="behind"
      className="behind"
      data-scene="behind"
      aria-labelledby="behind-title"
    >
      <div className="behind-front">
        <p data-read>
          From this side you only see shadows. Keep scrolling to walk around the
          cloth.
        </p>
      </div>
      <div className="behind-back" data-part="arrive">
        <h2 id="behind-title">One person moves them all</h2>
        <p>
          In Javanese shadow theatre he is the dalang. He speaks every voice,
          moves every puppet and gives the musicians their cues, through the
          night until dawn.
        </p>
        <p>
          I work the same way, with {troupeSize} AI agents. I decide what gets
          made and what is good enough. They write, test, draw, look things up
          and tidy up after me.
        </p>
      </div>
      <Troupe />
    </section>
  );
}
