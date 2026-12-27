/** Emblems on the tree of life, in the tree's own units (base at 0, 0). */
export const fruits = [
  { label: "Ogmo", href: "#ogmo", x: 261, y: -400 },
  { label: "Nouveau", href: "#nouveau", x: -261, y: -400 },
  { label: "Titik Malam", href: "#titik-malam", x: 282, y: -622 },
  { label: "The kingdom", href: "#kingdom", x: -282, y: -622 },
  { label: "Open Captions", href: "/projects/open-captions", x: 234, y: -852 },
  { label: "Fira", href: "/projects/fira", x: -234, y: -852 },
  { label: "ACR Asia", href: "/projects/acr-asia", x: 148, y: -1052 },
  { label: "AGAVI Institute", href: "/projects/agavi", x: -148, y: -1052 },
  { label: "Weddings", href: "/projects/wedding-invitations", x: 75, y: -1214 },
  { label: "Desti Florist", href: "/projects/desti-florist", x: -75, y: -1214 },
] as const;

export const TREE = { width: 890, height: 1609, top: -1604 } as const;
