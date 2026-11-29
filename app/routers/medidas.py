from fastapi import APIRouter, Depends, Request
from fastapi.responses import RedirectResponse
from pydantic import ValidationError
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Usuario
from app.schemas import FAIXAS, MedidasIn
from app.security import usuario_logado
from app.services import codigo_ativo, excluir_medidas, gerar_novo_codigo, salvar_medidas
from app.templating import templates

router = APIRouter(include_in_schema=False)

CAMPOS = list(FAIXAS)


def _formatar(valor) -> str:
    return f"{float(valor):.1f}".rstrip("0").rstrip(".").replace(".", ",")


def _ler_formulario(form) -> tuple[dict, dict]:
    dados, erros = {}, {}
    for campo in CAMPOS:
        valor = (form.get(campo) or "").strip().replace(",", ".")
        dados[campo] = valor
        if not valor:
            erros[campo] = "Campo obrigatório."
    return dados, erros


@router.get("/medidas")
def medidas_form(request: Request, usuario: Usuario = Depends(usuario_logado)):
    m = usuario.medidas
    dados = {c: (_formatar(getattr(m, c)) if m else "") for c in CAMPOS}
    return templates.TemplateResponse(
        request, "medidas_form.html", {"usuario": usuario, "dados": dados, "erros": {}, "editando": bool(m)}
    )


@router.post("/medidas")
async def medidas_salvar(request: Request, usuario: Usuario = Depends(usuario_logado), db: Session = Depends(get_db)):
    form = await request.form()
    dados, erros = _ler_formulario(form)
    editando = usuario.medidas is not None

    if not erros:
        try:
            salvar_medidas(db, usuario, MedidasIn(**dados))
            return RedirectResponse("/painel?salvo=1", status_code=303)
        except ValidationError as e:
            for erro in e.errors():
                campo = erro["loc"][0]
                minimo, maximo = FAIXAS[campo]
                if erro["type"] in ("decimal_parsing", "int_parsing", "int_from_float"):
                    erros[campo] = "Use apenas números." if campo != "numero_calcado" else "Use um número inteiro."
                else:
                    erros[campo] = f"Valor fora do esperado ({minimo} a {maximo})."

    return templates.TemplateResponse(
        request,
        "medidas_form.html",
        {"usuario": usuario, "dados": dados, "erros": erros, "editando": editando},
        status_code=422,
    )


@router.get("/painel")
def painel(request: Request, usuario: Usuario = Depends(usuario_logado)):
    if usuario.medidas is None:
        return RedirectResponse("/medidas", status_code=303)
    return templates.TemplateResponse(
        request,
        "painel.html",
        {
            "usuario": usuario,
            "medidas": usuario.medidas,
            "codigo": codigo_ativo(usuario.medidas),
            "aviso": request.query_params.get("salvo") or request.query_params.get("novo"),
        },
    )


@router.get("/codigo/novo")
def novo_codigo_form(request: Request, usuario: Usuario = Depends(usuario_logado)):
    if usuario.medidas is None:
        return RedirectResponse("/medidas", status_code=303)
    return templates.TemplateResponse(
        request,
        "novo_codigo.html",
        {"usuario": usuario, "medidas": usuario.medidas, "codigo": codigo_ativo(usuario.medidas)},
    )


@router.post("/codigo/novo")
def novo_codigo(usuario: Usuario = Depends(usuario_logado), db: Session = Depends(get_db)):
    if usuario.medidas is None:
        return RedirectResponse("/medidas", status_code=303)
    gerar_novo_codigo(db, usuario.medidas)
    return RedirectResponse("/painel?novo=1", status_code=303)


@router.get("/medidas/excluir")
def excluir_medidas_form(request: Request, usuario: Usuario = Depends(usuario_logado)):
    if usuario.medidas is None:
        return RedirectResponse("/medidas", status_code=303)
    return templates.TemplateResponse(
        request,
        "excluir_medidas.html",
        {"usuario": usuario, "medidas": usuario.medidas, "codigo": codigo_ativo(usuario.medidas)},
    )


@router.post("/medidas/excluir")
def excluir_medidas_post(usuario: Usuario = Depends(usuario_logado), db: Session = Depends(get_db)):
    excluir_medidas(db, usuario)
    return RedirectResponse("/medidas?excluidas=1", status_code=303)

