import Link from "next/link";

const ITEMS = [
  { href: "/", label: "The show" },
  { href: "/projects", label: "Work" },
  { href: "/programme", label: "Programme" },
  { href: "/#contact", label: "Contact" },
];

/** The banana trunk at the foot of the screen, where puppets are planted. */
export function Debog() {
  return (
    <nav className="debog" aria-label="Main">
      <ul>
        {ITEMS.map((item) => (
          <li key={item.href}>
            <Link href={item.href}>{item.label}</Link>
          </li>
        ))}
      </ul>
    </nav>
  );
}
