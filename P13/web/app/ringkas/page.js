
"use client";

import { useState } from "react";

export default function Ringkas() {
  const [teks, setTeks] = useState("");
  const [hasil, setHasil] = useState(null);
  const [memuat, setMemuat] = useState(false);
  const [status, setStatus] = useState("");
  const [error, setError] = useState("");
  const [controller, setController] = useState(null);

  async function ringkas() {
    const abortController = new AbortController();

    setController(abortController);
    setMemuat(true);
    setStatus("Sedang memproses pengumuman, perkiraan 10–60 detik...");
    setError("");
    setHasil(null);

    try {
      const response = await fetch("http://127.0.0.1:8000/ringkas", {
        method: "POST",
        headers: {
          "Content-Type": "application/json"
        },
        body: JSON.stringify({ teks }),
        signal: abortController.signal
      });

      const data = await response.json();

      if (!response.ok) {
        if (response.status === 502) {
          throw new Error("Hasil AI tidak sesuai format. Silakan coba lagi.");
        }

        throw new Error(data.detail || "Terjadi kesalahan saat memproses teks.");
      }

      setHasil(data);
      setStatus("Ringkasan berhasil dibuat.");
    } catch (err) {
      if (err.name === "AbortError") {
        setStatus("Proses ringkasan dibatalkan.");
      } else {
       setError(
  err.name === "TypeError"
    ? "Layanan AI tidak dapat dihubungi. Pastikan server FastAPI berjalan."
    : err.message || "Terjadi kesalahan saat memproses pengumuman."
);
        setStatus("");
      }
    } finally {
      setMemuat(false);
      setController(null);
    }
  }

  function batalkan() {
    if (controller) {
      controller.abort();
    }
  }

  return (
    <main>
      <h1>Ringkas pengumuman</h1>

      <p>Masukkan pengumuman yang ingin diringkas.</p>

      <textarea
        value={teks}
        onChange={(e) => setTeks(e.target.value)}
        placeholder="Masukkan teks pengumuman minimal 50 karakter..."
        rows={10}
        style={{ width: "100%", padding: "12px" }}
      />

      <p>{teks.length}/4600 karakter</p>

      <button
        onClick={ringkas}
        disabled={memuat || teks.trim().length < 50 || teks.length > 4600}
      >
        {memuat ? "Memproses..." : "Ringkas"}
      </button>

      {memuat && (
        <button onClick={batalkan} style={{ marginLeft: "10px" }}>
          Batalkan
        </button>
      )}

      {status && <p>{status}</p>}

      {error && <p style={{ color: "red" }}>{error}</p>}

      {hasil && (
        <section>
          <h2>Dibuat AI</h2>

          <label>Kategori:</label>
          <input
            value={hasil.kategori}
            onChange={(e) =>
              setHasil({ ...hasil, kategori: e.target.value })
            }
          />

          <label>Hasil ringkasan:</label>

          {hasil.poin.map((poin, index) => (
            <textarea
              key={index}
              value={poin}
              rows={2}
              style={{ width: "100%", padding: "10px", marginTop: "8px" }}
              onChange={(e) => {
                const poinBaru = [...hasil.poin];
                poinBaru[index] = e.target.value;
                setHasil({ ...hasil, poin: poinBaru });
              }}
            />
          ))}
        </section>
      )}
    </main>
  );
}
