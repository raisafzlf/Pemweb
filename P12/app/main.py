
from datetime import date

from fastapi import FastAPI, HTTPException, Response, Depends
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from sqlalchemy import select
from sqlalchemy.orm import Session

from .database import get_db
from .models import Matkul, Kategori, Item

app = FastAPI(title="API KRS dan Jurnal Olahraga dengan PostgreSQL")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "http://localhost:5173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class MatkulIn(BaseModel):
    kode: str = Field(pattern=r"^IF\d{2}-\d{5}$")
    nama: str = Field(min_length=3)
    sks: int = Field(ge=1, le=6)
    deskripsi: str | None = None


class ItemIn(BaseModel):
    judul: str = Field(min_length=3, max_length=150)
    kategori_id: int
    tanggal: date
    durasi: int = Field(gt=0)
    kalori: int = Field(ge=0)


@app.get("/")
def beranda():
    return {"pesan": "API KRS dan Jurnal Olahraga berjalan"}


@app.get("/matkul")
def daftar_matkul(
    sks: int | None = None,
    batas: int = 11,
    db: Session = Depends(get_db)
):
    query = select(Matkul)

    if sks is not None:
        query = query.where(Matkul.sks == sks)

    query = query.order_by(Matkul.id).limit(batas)
    return db.scalars(query).all()


@app.get("/matkul/{kode}")
def detail_matkul(kode: str, db: Session = Depends(get_db)):
    matkul = db.scalar(select(Matkul).where(Matkul.kode == kode))

    if matkul is None:
        raise HTTPException(status_code=404, detail="Mata kuliah tidak ditemukan")

    return matkul


@app.post("/matkul", status_code=201)
def tambah(m: MatkulIn, db: Session = Depends(get_db)):
    matkul = db.scalar(select(Matkul).where(Matkul.kode == m.kode))

    if matkul is not None:
        raise HTTPException(status_code=409, detail="Kode mata kuliah sudah ada")

    baru = Matkul(**m.model_dump())
    db.add(baru)
    db.commit()
    db.refresh(baru)

    return baru


@app.put("/matkul/{kode}")
def ubah(kode: str, m: MatkulIn, db: Session = Depends(get_db)):
    matkul = db.scalar(select(Matkul).where(Matkul.kode == kode))

    if matkul is None:
        raise HTTPException(status_code=404, detail="Mata kuliah tidak ditemukan")

    kode_lain = db.scalar(
        select(Matkul).where(Matkul.kode == m.kode, Matkul.id != matkul.id)
    )

    if kode_lain is not None:
        raise HTTPException(status_code=409, detail="Kode mata kuliah sudah ada")

    for key, value in m.model_dump().items():
        setattr(matkul, key, value)

    db.commit()
    db.refresh(matkul)

    return matkul


@app.delete("/matkul/{kode}", status_code=204)
def hapus(kode: str, db: Session = Depends(get_db)):
    matkul = db.scalar(select(Matkul).where(Matkul.kode == kode))

    if matkul is None:
        raise HTTPException(status_code=404, detail="Mata kuliah tidak ditemukan")

    db.delete(matkul)
    db.commit()

    return Response(status_code=204)


@app.get("/kategori")
def daftar_kategori(db: Session = Depends(get_db)):
    return db.scalars(select(Kategori).order_by(Kategori.id)).all()


@app.get("/olahraga")
def daftar_olahraga(db: Session = Depends(get_db)):
    items = db.scalars(
        select(Item).order_by(Item.id)
    ).all()

    return [
        {
            "id": item.id,
            "judul": item.judul,
            "kategori_id": item.kategori_id,
            "kategori": item.kategori.nama,
            "tanggal": item.tanggal,
            "durasi": item.durasi,
            "kalori": item.kalori,
        }
        for item in items
    ]


@app.get("/olahraga/{id}")
def detail_olahraga(id: int, db: Session = Depends(get_db)):
    item = db.scalar(select(Item).where(Item.id == id))

    if item is None:
        raise HTTPException(status_code=404, detail="Aktivitas tidak ditemukan")

    return {
        "id": item.id,
        "judul": item.judul,
        "kategori_id": item.kategori_id,
        "kategori": item.kategori.nama,
        "tanggal": item.tanggal,
        "durasi": item.durasi,
        "kalori": item.kalori,
    }


@app.post("/olahraga", status_code=201)
def tambah_olahraga(data: ItemIn, db: Session = Depends(get_db)):
    kategori = db.get(Kategori, data.kategori_id)

    if kategori is None:
        raise HTTPException(status_code=404, detail="Kategori tidak ditemukan")

    item = Item(**data.model_dump())
    db.add(item)
    db.commit()
    db.refresh(item)

    return {
        "id": item.id,
        "judul": item.judul,
        "kategori_id": item.kategori_id,
        "kategori": kategori.nama,
        "tanggal": item.tanggal,
        "durasi": item.durasi,
        "kalori": item.kalori,
    }


@app.put("/olahraga/{id}")
def ubah_olahraga(id: int, data: ItemIn, db: Session = Depends(get_db)):
    item = db.get(Item, id)

    if item is None:
        raise HTTPException(status_code=404, detail="Aktivitas tidak ditemukan")

    kategori = db.get(Kategori, data.kategori_id)

    if kategori is None:
        raise HTTPException(status_code=404, detail="Kategori tidak ditemukan")

    for key, value in data.model_dump().items():
        setattr(item, key, value)

    db.commit()
    db.refresh(item)

    return {
        "id": item.id,
        "judul": item.judul,
        "kategori_id": item.kategori_id,
        "kategori": kategori.nama,
        "tanggal": item.tanggal,
        "durasi": item.durasi,
        "kalori": item.kalori,
    }


@app.delete("/olahraga/{id}", status_code=204)
def hapus_olahraga(id: int, db: Session = Depends(get_db)):
    item = db.get(Item, id)

    if item is None:
        raise HTTPException(status_code=404, detail="Aktivitas tidak ditemukan")

    db.delete(item)
    db.commit()

    return Response(status_code=204)
