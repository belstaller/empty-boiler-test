import type { Metadata } from "next";
import "./globals.css";

export const metadata: Metadata = {
  title: "t",
  description: "Production-ready FastAPI + Next.js application",
};

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html lang="en">
      <body className="min-h-screen antialiased">{children}</body>
    </html>
  );
}
