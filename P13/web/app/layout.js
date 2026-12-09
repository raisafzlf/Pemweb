import './globals.css';

export const metadata = {
  title: 'AI Ringkas Pengumuman',
  description: 'Aplikasi untuk meringkas pengumuman mahasiswa'
};

export default function RootLayout({ children }) {
  return (
    <html lang="id">
      <body>{children}</body>
    </html>
  );
}
