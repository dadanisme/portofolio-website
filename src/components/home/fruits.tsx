import Link from "next/link";
import type { CSSProperties } from "react";
import { fruits, TREE } from "@/content/fruits";

/** The tree is also a map: every fruit opens the project it stands for. */
export function Fruits() {
  return (
    <nav
      className="fruits"
      data-part="fruits"
      aria-label="Projects on the tree"
    >
      <ul>
        {fruits.map(({ label, href, x, y }) => (
          <li
            key={href}
            style={
              {
                left: `${50 + (x / TREE.width) * 100}%`,
                top: `${((y - TREE.top) / TREE.height) * 100}%`,
              } as CSSProperties
            }
          >
            <Link href={href}>
              <span>{label}</span>
            </Link>
          </li>
        ))}
      </ul>
    </nav>
  );
}
