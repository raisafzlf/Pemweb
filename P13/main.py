import os
from typing import Literal
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field, ValidationError

load_dotenv()
MODE = os.environ.get("LLM_MODE", "tiruan")
app = FastAPI(title="API Ringkas")
app.add_middleware(CORSMiddleware, allow_origins=["http://localhost:3000"], allow_methods=["*"], allow_headers=["*"])


class TeksIn(BaseModel):
    teks: str = Field(min_length=50, max_length=4600)


class Ringkasan(BaseModel):
    poin: list[str] = Field(min_length=1, max_length=3)
    kategori: Literal["akademik", "kegiatan", "beasiswa", "lainnya"]


@app.post("/ringkas", response_model=Ringkasan)
async def ringkas(m: TeksIn):
    if MODE == "tiruan":
        return Ringkasan(
            poin=[
                "Pengumuman berisi informasi penting untuk mahasiswa.",
                "Mahasiswa diminta memperhatikan informasi dan ketentuan yang disampaikan."
            ],
            kategori="lainnya"
        )

    raise HTTPException(status_code=503, detail="Model AI belum tersedia")


# TODO 2: fungsi tanya_llm dan prompt sistem