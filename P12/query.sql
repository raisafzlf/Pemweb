-- 1. Menambahkan data mahasiswa
INSERT INTO mahasiswa (nim, nama)
VALUES ('124140006', 'Raisa Fazila Faisal');

-- 2. Mengambil 3 mata kuliah semester 3
INSERT INTO krs (mahasiswa_id, matkul_id, semester)
SELECT m.id, mk.id, 3
FROM mahasiswa m
CROSS JOIN matkul mk
WHERE m.nim = '124140006'
AND mk.kode IN ('IF25-22014', 'IF25-22017', 'IF25-21012');

-- 3. Menampilkan KRS semester 3 dengan JOIN tiga tabel
SELECT
    m.nim,
    m.nama,
    mk.kode,
    mk.nama AS mata_kuliah,
    mk.sks,
    k.semester
FROM krs k
JOIN mahasiswa m ON k.mahasiswa_id = m.id
JOIN matkul mk ON k.matkul_id = mk.id
WHERE k.semester = 3
ORDER BY m.nim, mk.kode;

-- 4. Menghitung total SKS mahasiswa lebih dari 6
SELECT
    m.nim,
    m.nama,
    SUM(mk.sks) AS total_sks
FROM krs k
JOIN mahasiswa m ON k.mahasiswa_id = m.id
JOIN matkul mk ON k.matkul_id = mk.id
GROUP BY m.id, m.nim, m.nama
HAVING SUM(mk.sks) > 6
ORDER BY m.nim;
