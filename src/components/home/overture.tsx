import Link from "next/link";
import { Still } from "@/components/media/still";
import { troupeSize } from "@/content/site";
import { Fruits } from "./fruits";

export function Overture() {
  return (
    <section className="overture" data-scene="overture" aria-labelledby="name">
      <h1 id="name" className="overture-name">
        <span className="word" data-part="word">
          Ram
          <i data-part="peg" />
        </span>
        <span className="tree" data-part="tree">
          <Still puppet="kayon" first />
        </span>
        <span className="word" data-part="word">
          dan
          <i data-part="peg" />
        </span>
      </h1>
      <Fruits />
      <div className="overture-text">
        <p data-read>
          I build apps, games and small worlds from Indonesia, with a troupe of{" "}
          {troupeSize} AI agents.
        </p>
        <p className="actions" data-read>
          <a className="button" href="#behind">
            Start the show
          </a>
          <Link className="link" href="/programme">
            Read the programme
          </Link>
        </p>
      </div>
    </section>
  );
}
