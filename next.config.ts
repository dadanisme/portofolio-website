import type { NextConfig } from "next";

const nextConfig: NextConfig = {
  reactCompiler: true,
  turbopack: { root: import.meta.dirname },
  async redirects() {
    return [
      { source: "/contact", destination: "/#contact", permanent: true },
      { source: "/work/:path*", destination: "/projects/:path*", permanent: true },
      { source: "/cv", destination: "/programme", permanent: true },
      { source: "/resume", destination: "/programme", permanent: true },
    ];
  },
  async headers() {
    return [
      {
        source: "/puppets/:path*",
        headers: [
          { key: "Cache-Control", value: "public, max-age=604800, stale-while-revalidate=2592000" },
        ],
      },
    ];
  },
};

export default nextConfig;
