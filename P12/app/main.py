
from fastapi import FastAPI, HTTPException, Response, Depends
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from sqlalchemy import select
from sqlalchemy.orm import Session

from .database import get_db
from .models import Matkul

app = FastAPI(title="API KRS dengan PostgreSQL")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class MatkulIn(BaseModel):
    kode: str = Field(pattern=r"^IF\d{2}-\d{5}$")
    nama: str = Field(min_length=3)
    sks: int = Field(ge=1, le=6)
    deskripsi: str | None = None


@app.get("/")
def beranda():
    return {"pesan": "API KRS berjalan"}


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