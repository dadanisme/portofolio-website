import Link from "next/link";

export function Overture() {
  return (
    <section className="overture" data-scene="overture" aria-labelledby="name">
      <h1 id="name" className="sr-only">
        Ramdan
      </h1>
      <div className="overture-art" aria-hidden="true">
        <div className="word" data-part="word" data-word="ram" />
        <div className="tree" data-part="tree" />
        <div className="word" data-part="word" data-word="dan" />
      </div>
      <div className="overture-text">
        <p>
          I build apps, games and small worlds from Indonesia, with a troupe of
          62 AI agents.
        </p>
        <p className="actions">
          <a className="button" href="#behind">
            Start the show
          </a>
          <Link href="/programme">Read the programme</Link>
        </p>
      </div>
    </section>
  );
}
