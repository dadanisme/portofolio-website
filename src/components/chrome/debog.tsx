"use client";

import Link from "next/link";
import { usePathname } from "next/navigation";
import { MotionToggle } from "./motion-toggle";
import { SoundToggle } from "./sound-toggle";
import { WalkingTree } from "./walking-tree";

const ITEMS = [
  { href: "/", label: "Show" },
  { href: "/projects", label: "Work" },
  { href: "/programme", label: "Programme" },
  { href: "/#contact", label: "Contact" },
];

/** The banana trunk at the foot of the screen, where puppets are planted. */
export function Debog() {
  const path = usePathname();
  const current = (href: string) =>
    href === "/" ? path === "/" : path.startsWith(href);

  return (
    <nav className="debog" aria-label="Main">
      {path === "/" && <WalkingTree />}
      <div className="debog-row">
        <ul>
          {ITEMS.map(({ href, label }) => (
            <li key={href}>
              <Link
                href={href}
                aria-current={current(href) ? "page" : undefined}
              >
                {label}
              </Link>
            </li>
          ))}
        </ul>
        <div className="debog-tools">
          <SoundToggle />
          <MotionToggle />
        </div>
      </div>
    </nav>
  );
}
