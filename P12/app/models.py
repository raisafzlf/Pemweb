from sqlalchemy import String, Integer, Text, Date, ForeignKey, CheckConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship
from datetime import date
from .database import Base


class Matkul(Base):
    __tablename__ = "matkul"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    kode: Mapped[str] = mapped_column(String(12), unique=True, nullable=False)
    nama: Mapped[str] = mapped_column(Text, nullable=False)
    sks: Mapped[int] = mapped_column(Integer, nullable=False)
    deskripsi: Mapped[str | None] = mapped_column(Text, nullable=True)


class Kategori(Base):
    __tablename__ = "kategori"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    nama: Mapped[str] = mapped_column(String(100), unique=True, nullable=False)

    items: Mapped[list["Item"]] = relationship(back_populates="kategori")


class Item(Base):
    __tablename__ = "item"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    judul: Mapped[str] = mapped_column(String(150), nullable=False)
    kategori_id: Mapped[int] = mapped_column(ForeignKey("kategori.id", ondelete="RESTRICT"), nullable=False)
    tanggal: Mapped[date] = mapped_column(Date, nullable=False)
    durasi: Mapped[int] = mapped_column(Integer, nullable=False)
    kalori: Mapped[int] = mapped_column(Integer, nullable=False)

    kategori: Mapped["Kategori"] = relationship(back_populates="items")

    __table_args__ = (
        CheckConstraint("durasi > 0", name="ck_item_durasi"),
        CheckConstraint("kalori >= 0", name="ck_item_kalori"),
    )
