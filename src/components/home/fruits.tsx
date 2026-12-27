import Link from "next/link";
import type { CSSProperties } from "react";
import { fruits, TREE } from "@/content/fruits";

const place = (x: number, y: number): CSSProperties => ({
  left: `${50 + (x / TREE.width) * 100}%`,
  top: `${((y - TREE.top) / TREE.height) * 100}%`,
});

/** The tree is also a map: every fruit opens the project it stands for. */
export function Fruits() {
  return (
    <nav
      className="fruits"
      data-part="fruits"
      aria-label="Projects on the tree"
    >
      <ul>
        {fruits.map(({ label, href, x, y }) => {
          // Jumps on this page stay with the browser, and so does its Back.
          const To = href.startsWith("#") ? "a" : Link;
          return (
            <li key={href} style={place(x, y)}>
              <To href={href}>
                <span>{label}</span>
              </To>
            </li>
          );
        })}
      </ul>
    </nav>
  );
}
