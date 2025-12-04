import "./globals.css";
import type { Metadata } from "next";

export const metadata: Metadata = {
  title: "OmniAgent SaaS",
  description: "Multi-tenant AI lead capture platform",
};

export default function RootLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  );
}
