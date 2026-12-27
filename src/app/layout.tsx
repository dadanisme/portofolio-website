import type { Metadata, Viewport } from "next";
import { Commissioner, Inknut_Antiqua } from "next/font/google";
import { Debog } from "@/components/chrome/debog";
import { StageHost } from "@/components/stage/stage-host";
import { site } from "@/content/site";
import "./globals.css";

const display = Inknut_Antiqua({
  variable: "--font-display",
  subsets: ["latin"],
  weight: ["700", "900"],
  display: "swap",
});

const text = Commissioner({
  variable: "--font-text",
  subsets: ["latin"],
  axes: ["FLAR"],
  display: "swap",
});

export const metadata: Metadata = {
  metadataBase: new URL(site.url),
  title: { default: site.title, template: `%s | ${site.brand}` },
  description: site.description,
  authors: [{ name: site.fullName, url: site.url }],
  creator: site.fullName,
  alternates: { canonical: "/" },
  openGraph: {
    type: "website",
    locale: "en_US",
    url: "/",
    siteName: site.brand,
    title: site.title,
    description: site.description,
  },
  twitter: { card: "summary_large_image" },
};

export const viewport: Viewport = {
  themeColor: "#160803",
  colorScheme: "dark",
};

export default function RootLayout({
  children,
}: Readonly<{ children: React.ReactNode }>) {
  return (
    <html lang="en" className={`${display.variable} ${text.variable}`}>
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
