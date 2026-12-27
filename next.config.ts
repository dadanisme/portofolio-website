import type { NextConfig } from "next";

const moved = (source: string, destination: string) => ({
  source,
  destination,
  permanent: true,
});

const DAY = 86400;
const keep = (source: string, seconds: number) => ({
  source,
  headers: [
    {
      key: "Cache-Control",
      value: `public, max-age=${seconds}, stale-while-revalidate=${30 * DAY}`,
    },
  ],
});

const nextConfig: NextConfig = {
  reactCompiler: true,
  turbopack: { root: import.meta.dirname },
  async redirects() {
    return [
      moved("/contact", "/#contact"),
      moved("/work", "/projects"),
      moved("/cv", "/programme"),
      moved("/resume", "/programme"),
    ];
  },
  async headers() {
    return [
      keep("/puppets/:path*", 7 * DAY),
      keep("/kingdom/:path*", 7 * DAY),
      keep("/work/:path*", 7 * DAY),
    ];
  },
};

export default nextConfig;
