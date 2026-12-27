"use client";

import Link from "next/link";
import { usePathname } from "next/navigation";
import { MotionToggle } from "./motion-toggle";
import { SoundToggle } from "./sound-toggle";
import { WalkingTree } from "./walking-tree";

const toTop = () => window.scrollTo({ top: 0 });

/** The banana trunk at the foot of the screen, where puppets are planted. */
export function Debog() {
  const path = usePathname();
  const home = path === "/";
  const mark = (here: boolean) => (here ? "page" : undefined);

  return (
    <nav className="debog" aria-label="Main">
      {home && <WalkingTree />}
      <div className="debog-row">
        <ul>
          <li>
            <Link
              href="/"
              aria-current={mark(home)}
              onClick={home ? toTop : undefined}
            >
              Show
            </Link>
          </li>
          <li>
            <Link
              href="/projects"
              aria-current={mark(path.startsWith("/projects"))}
            >
              Work
            </Link>
          </li>
          <li>
            <Link href="/programme" aria-current={mark(path === "/programme")}>
              Programme
            </Link>
          </li>
          <li>
            {home ? (
              <a href="#contact">Contact</a>
            ) : (
              <Link href="/#contact">Contact</Link>
            )}
          </li>
        </ul>
        <div className="debog-tools">
          <SoundToggle />
          <MotionToggle />
        </div>
      </div>
    </nav>
  );
}
