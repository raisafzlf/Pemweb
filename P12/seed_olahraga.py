
from datetime import datetime
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.database import engine
from app.models import Kategori, Item


data = [
    ("Yoga", "Fleksibilitas", "23-09-2026", 45, 150),
    ("Futsal", "Olahraga Permainan", "25-09-2026", 60, 450),
    ("Jogging", "Kardio", "27-09-2026", 30, 300),
    ("Pull-up", "Strength", "29-09-2026", 15, 80),
    ("Pilates", "Fleksibilitas", "01-10-2026", 40, 130),
    ("Berenang", "Kardio", "03-10-2026", 30, 195),
    ("Basket", "Olahraga Permainan", "05-10-2026", 45, 320),
    ("Senam", "Kardio", "07-10-2026", 40, 280),
    ("Angkat Beban", "Strength", "09-10-2026", 45, 315),
    ("Badminton", "Olahraga Permainan", "11-10-2026", 45, 268),
]

with Session(engine) as db:
    kategori_map = {}

    for nama in ["Fleksibilitas", "Olahraga Permainan", "Kardio", "Strength"]:
        kategori = db.scalar(
            select(Kategori).where(Kategori.nama == nama)
        )

        if kategori is None:
            kategori = Kategori(nama=nama)
            db.add(kategori)
            db.flush()

        kategori_map[nama] = kategori.id

    for judul, nama_kategori, tanggal, durasi, kalori in data:
        item = db.scalar(
            select(Item).where(
                Item.judul == judul,
                Item.tanggal == datetime.strptime(tanggal, "%d-%m-%Y").date()
            )
        )

        if item is None:
            item = Item(
                judul=judul,
                kategori_id=kategori_map[nama_kategori],
                tanggal=datetime.strptime(tanggal, "%d-%m-%Y").date(),
                durasi=durasi,
                kalori=kalori
            )
            db.add(item)

    db.commit()

    print("Data kategori dan aktivitas berhasil dimasukkan.")
