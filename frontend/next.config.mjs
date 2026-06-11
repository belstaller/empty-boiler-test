/** @type {import('next').NextConfig} */
const nextConfig = {
  output: "standalone", // Enables Docker multi-stage optimised build

  // Proxy /api/* → backend to avoid CORS in development
  async rewrites() {
    const apiUrl = process.env.NEXT_PUBLIC_API_URL ?? "http://localhost:8000";
    return [
      {
        source: "/api/backend/:path*",
        destination: `${apiUrl}/api/v1/:path*`,
      },
    ];
  },
};

export default nextConfig;
