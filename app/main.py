from pathlib import Path

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from starlette.exceptions import HTTPException as StarletteHTTPException

from app import models  # noqa: F401
from app.database import Base, engine
from app.routers import api, auth, medidas, paginas
from app.security import LoginNecessario
from app.templating import templates

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Fitto API",
    description=(
        "API pública do Fitto para lojistas. A cliente informa o código Fitto no checkout "
        "e a loja consulta as medidas para sugerir o tamanho certo."
    ),
    version="1.0.0",
    docs_url="/docs",
    redoc_url=None,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["GET"],
    allow_headers=["*"],
)

app.mount("/static", StaticFiles(directory=Path(__file__).parent / "static"), name="static")

app.include_router(paginas.router)
app.include_router(auth.router)
app.include_router(medidas.router)
app.include_router(api.router)


@app.get("/health", tags=["Status"], summary="Verificar se o sistema está no ar")
def health():
    return {"status": "ok", "app": "Fitto"}


@app.exception_handler(LoginNecessario)
def redirecionar_login(request: Request, exc: LoginNecessario):
    return RedirectResponse("/login", status_code=303)


@app.exception_handler(StarletteHTTPException)
def erro_http(request: Request, exc: StarletteHTTPException):
    if request.url.path.startswith("/api/") or exc.status_code != 404:
        return JSONResponse({"detail": exc.detail}, status_code=exc.status_code, headers=getattr(exc, "headers", None))
    return templates.TemplateResponse(request, "404.html", {}, status_code=404)

