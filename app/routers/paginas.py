import re

from fastapi import APIRouter, Depends, Request
from fastapi.responses import RedirectResponse
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import CodigoAcesso
from app.security import usuario_opcional
from app.templating import templates

router = APIRouter(include_in_schema=False)


@router.get("/")
def inicio(request: Request, usuario=Depends(usuario_opcional)):
    if usuario:
        return RedirectResponse("/painel", status_code=303)
    return templates.TemplateResponse(request, "index.html", {})


@router.get("/lojistas")
def lojistas(
    request: Request, codigo: str = "", db: Session = Depends(get_db), usuario=Depends(usuario_opcional)
):
    codigo = codigo.strip().upper()
    resultado, erro = None, None
    if codigo:
        if not re.fullmatch(r"[A-Z0-9]{8}", codigo):
            erro = "O código tem 8 letras e números."
        else:
            registro = db.scalar(
                select(CodigoAcesso).where(CodigoAcesso.codigo == codigo, CodigoAcesso.ativo.is_(True))
            )
            if registro is None:
                erro = "Código não encontrado."
            else:
                resultado = registro.medidas
    return templates.TemplateResponse(
        request, "lojistas.html", {"codigo": codigo, "resultado": resultado, "erro": erro, "usuario": usuario}
    )


@router.get("/lojistas/documentacao")
def documentacao(request: Request, usuario=Depends(usuario_opcional)):
    base = str(request.base_url).rstrip("/")
    return templates.TemplateResponse(request, "documentacao.html", {"base": base, "usuario": usuario})
