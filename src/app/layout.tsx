import type { Metadata, Viewport } from "next";
import { Commissioner, Inknut_Antiqua } from "next/font/google";
import { Debog } from "@/components/chrome/debog";
import { StageHost } from "@/components/stage/stage-host";
import { pageMeta } from "@/content/meta";
import { site } from "@/content/site";
import "./globals.css";

const display = Inknut_Antiqua({
  variable: "--font-inknut",
  subsets: ["latin"],
  weight: ["900"],
  display: "swap",
});

const text = Commissioner({
  variable: "--font-commissioner",
  subsets: ["latin"],
  axes: ["FLAR"],
  display: "swap",
});

export const metadata: Metadata = {
  ...pageMeta({
    title: site.title,
    description: site.description,
    path: "/",
    share: "home",
    alt: "The name Ramdan as leather letters around the tree of life, on a lamp-lit cloth.",
  }),
  metadataBase: new URL(site.url),
  title: { default: site.title, template: `%s | ${site.brand}` },
  authors: [{ name: site.fullName, url: site.url }],
  creator: site.fullName,
};

export const viewport: Viewport = {
  themeColor: "#1b0c05",
  colorScheme: "light",
};

/**
 * Runs before the first paint. The page is sent as if there were no stage, so
 * it is complete without JavaScript or WebGL; this clears the way for both.
 */
const EARLY = `(function(d){if(window.WebGL2RenderingContext)delete d.stage;try{if(localStorage.getItem("ramdan:motion")==="still")d.motion="still"}catch(e){}})(document.documentElement.dataset)`;

export default function RootLayout({
  children,
}: Readonly<{ children: React.ReactNode }>) {
  return (
    <html
      lang="en"
      data-stage="off"
      className={`${display.variable} ${text.variable}`}
      suppressHydrationWarning
    >
      <head>
        <script dangerouslySetInnerHTML={{ __html: EARLY }} />
      </head>
      <body>
        <a className="skip" href="#main">
          Skip to content
        </a>
        <StageHost />
        <main id="main">{children}</main>
        <Debog />
      </body>
    </html>
  );
}
