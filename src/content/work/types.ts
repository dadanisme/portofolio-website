export interface WorkLink {
  label: string;
  href: string;
}

export interface Work {
  slug: string;
  name: string;
  /** Sheet of the character that plays this project. */
  puppet: string;
  /** What it is, in a few words. */
  kind: string;
  years: string;
  /** One sentence for lists and search results. */
  line: string;
  /** What people see. */
  front: string[];
  does: string[];
  /** How it was made. */
  behind: string[];
  facts: [label: string, value: string][];
  links: WorkLink[];
  /** Names in media.json, strongest first. */
  media: string[];
  note?: string;
}
