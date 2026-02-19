import "./globals.css";
import Link from "next/link";
import type { ReactNode } from "react";

export const metadata = {
  title: "Sign Language Dashboard",
  description: "Frontend Next.js untuk deteksi bahasa isyarat"
};

export default function RootLayout({ children }: { children: ReactNode }) {
  return (
    <html lang="id">
      <body>
        <header className="header">
          <div className="container nav">
            <h1>Sign Language</h1>
            <nav>
              <Link href="/">Dashboard</Link>
              <Link href="/detect">Deteksi</Link>
              <Link href="/sessions">Sessions</Link>
            </nav>
          </div>
        </header>
        <main className="container">{children}</main>
      </body>
    </html>
  );
}
