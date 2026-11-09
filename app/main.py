from fastapi import FastAPI

from app.database import Base, engine
from app import models  # noqa: F401

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Fitto API",
    description="Sistema de medidas pessoais: cadastre uma vez, use em qualquer loja.",
    version="0.1.0",
)


@app.get("/health", tags=["status"])
def health():
    return {"status": "ok", "app": "Fitto"}
