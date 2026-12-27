import sizes from "@/content/stills.json";

interface StillProps {
  puppet: string;
  /** The first picture of the page: load it before anything else. */
  first?: boolean;
}

/** A figure as a flat picture, until the stage draws the living one. */
export function Still({ puppet, first }: StillProps) {
  const [width, height] = (sizes as Record<string, number[]>)[puppet];
  return (
    // eslint-disable-next-line @next/next/no-img-element -- already the right size
    <img
      className="still"
      src={`/stills/${puppet}.webp`}
      width={width}
      height={height}
      alt=""
      loading={first ? "eager" : "lazy"}
      fetchPriority={first ? "high" : "auto"}
      decoding="async"
    />
  );
}
