// TODO 1.2: tampilkan 3 + (A mod 3) KartuMatkul dengan map dan key
// TODO 2: tombol Ambil mata kuliah, total SKS di atas, batas 20 + B SKS (butuh "use client")
// TODO 3: ganti array tetap dengan data dari /matkul.json (useEffect, teks memuat, pesan gagal)

"use client";

import { useEffect, useState } from "react";
import KartuMatkul from "../components/KartuMatkul";

export default function Beranda() {
  const [matkul, setMatkul] = useState([]);
  const [memuat, setMemuat] = useState(true);
  const [error, setError] = useState("");
  const [kode, setKode] = useState("");
  const [nama, setNama] = useState("");
  const [sks, setSks] = useState("");
  const [validasi, setValidasi] = useState({});

  useEffect(() => {
    fetch("http://127.0.0.1:8000/matkul?batas=3")
      .then((response) => {
        if (!response.ok) {
          throw new Error("Gagal mengambil data mata kuliah");
        }
        return response.json();
      })
      .then((data) => {
        setMatkul(data);
        setMemuat(false);
      })
      .catch(() => {
        setError("Data mata kuliah gagal dimuat");
        setMemuat(false);
      });
  }, []);

  async function tambahMatkul(e) {
    e.preventDefault();
    setValidasi({});
    setError("");

    const response = await fetch("http://127.0.0.1:8000/matkul", {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({
        kode,
        nama,
        sks: Number(sks),
      }),
    });

    const data = await response.json();

    if (response.status === 422) {
      const pesan = {};

      data.detail.forEach((item) => {
        const field = item.loc[item.loc.length - 1];
        pesan[field] = item.msg;
      });

      setValidasi(pesan);
      return;
    }

    if (!response.ok) {
      setError(data.detail || "Gagal menambahkan mata kuliah");
      return;
    }

    setMatkul([data, ...matkul].slice(0, 3));
    setKode("");
    setNama("");
    setSks("");
  }

  return (
    <main>
      <h1>Mata Kuliah</h1>

      <h2>Tambah Mata Kuliah</h2>

      <form onSubmit={tambahMatkul}>
        <div>
          <label>Kode Mata Kuliah</label>
          <input
            type="text"
            value={kode}
            onChange={(e) => setKode(e.target.value)}
          />
          {validasi.kode && <p role="alert">{validasi.kode}</p>}
        </div>

        <div>
          <label>Nama Mata Kuliah</label>
          <input
            type="text"
            value={nama}
            onChange={(e) => setNama(e.target.value)}
          />
          {validasi.nama && <p role="alert">{validasi.nama}</p>}
        </div>

        <div>
          <label>SKS</label>
          <input
            type="number"
            value={sks}
            onChange={(e) => setSks(e.target.value)}
          />
          {validasi.sks && <p role="alert">{validasi.sks}</p>}
        </div>

        <button type="submit">Tambah</button>
      </form>

      {error && <p role="alert">{error}</p>}

      <h2>Daftar Mata Kuliah</h2>

      {memuat && <p>Memuat data...</p>}

      {matkul.map((m) => (
        <KartuMatkul
          key={m.kode}
          kode={m.kode}
          nama={m.nama}
          sks={m.sks}
        />
      ))}
    </main>
  );
}
