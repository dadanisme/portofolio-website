import { downloads } from "@/content/game";

/** The public files of version 1.5, with everything that can go wrong. */
export function GameDownload() {
  return (
    <section
      id="play"
      className="download"
      aria-labelledby="play-title"
      data-read
    >
      <div className="download-words">
        <h2 id="play-title">Play it</h2>
        <p>
          Version 1.5 is free. The game is in Indonesian only, and you play it
          with a keyboard. Gamepads should work, but nobody has tried a real one
          yet.
        </p>
        <p>
          So far scripts have tested this version, not people. You may be the
          first to get stuck somewhere.
        </p>
      </div>
      {downloads.map(({ system, file, size, needs, warning, steps }) => (
        <div key={system} className="download-file">
          <h3>{system}</h3>
          <a className="button" href={file}>
            Download for {system}, {size}
          </a>
          <p>{needs}</p>
          <p>{warning}</p>
          <ol>
            {steps.map((step) => (
              <li key={step}>{step}</li>
            ))}
          </ol>
        </div>
      ))}
    </section>
  );
}
