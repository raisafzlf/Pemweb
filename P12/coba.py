
from sqlalchemy import select
from app.database import Session, engine
from app.models import Matkul

with Session(engine) as db:
    matkul_baru = Matkul(
        kode="IF25-22100",
        nama="Pemrograman Web Lanjut",
        sks=3
    )
    db.add(matkul_baru)
    print("Mata kuliah berhasil ditambahkan")

    query = select(Matkul).where(Matkul.sks == 3).order_by(Matkul.nama)
    hasil = db.scalars(query).all()

    for matkul in hasil:
        print(matkul.nama, "-", matkul.sks, "SKS")
