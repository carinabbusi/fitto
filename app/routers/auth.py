from fastapi import APIRouter, Depends, Form, Request
from fastapi.responses import RedirectResponse
from pydantic import ValidationError
from sqlalchemy.orm import Session

from app.config import COOKIE_NAME, COOKIE_SECURE, TOKEN_EXPIRA_DIAS
from app.database import get_db
from app.models import Usuario
from app.schemas import UsuarioCreate
from app.security import criar_token, gerar_hash, usuario_logado, usuario_opcional, verificar_senha
from app.services import buscar_usuario_por_email, excluir_conta
from app.templating import templates

router = APIRouter(include_in_schema=False)


def _logar(destino: str, usuario: Usuario) -> RedirectResponse:
    resposta = RedirectResponse(destino, status_code=303)
    resposta.set_cookie(
        COOKIE_NAME,
        criar_token(usuario.id),
        max_age=TOKEN_EXPIRA_DIAS * 24 * 3600,
        httponly=True,
        samesite="lax",
        secure=COOKIE_SECURE,
    )
    return resposta


def _deslogar(destino: str) -> RedirectResponse:
    resposta = RedirectResponse(destino, status_code=303)
    resposta.delete_cookie(COOKIE_NAME)
    return resposta


@router.get("/cadastro")
def cadastro_form(request: Request, usuario=Depends(usuario_opcional)):
    if usuario:
        return RedirectResponse("/painel", status_code=303)
    return templates.TemplateResponse(request, "cadastro.html", {"erros": {}, "dados": {}})


@router.post("/cadastro")
def cadastro(
    request: Request,
    nome: str = Form(""),
    email: str = Form(""),
    senha: str = Form(""),
    confirmar_senha: str = Form(""),
    termos: bool = Form(False),
    consentimento: bool = Form(False),
    db: Session = Depends(get_db),
):
    dados = {"nome": nome, "email": email, "termos": termos, "consentimento": consentimento}
    erros = {}

    try:
        novo = UsuarioCreate(nome=nome, email=email, senha=senha, consentimento_dados=consentimento)
    except ValidationError as e:
        for erro in e.errors():
            campo = erro["loc"][0]
            if campo == "nome":
                erros["nome"] = "Informe seu nome."
            elif campo == "email":
                erros["email"] = "Informe um e-mail válido."
            elif campo == "senha":
                erros["senha"] = "A senha precisa ter de 8 a 72 caracteres."
        novo = None

    if senha != confirmar_senha:
        erros["confirmar_senha"] = "As senhas não conferem."
    if not termos:
        erros["termos"] = "É preciso aceitar os termos para continuar."
    if novo and buscar_usuario_por_email(db, novo.email):
        erros["email"] = "Já existe uma conta com este e-mail."

    if erros:
        return templates.TemplateResponse(
            request, "cadastro.html", {"erros": erros, "dados": dados}, status_code=422
        )

    usuario = Usuario(
        nome=novo.nome,
        email=novo.email.lower(),
        senha_hash=gerar_hash(novo.senha),
        consentimento_dados=novo.consentimento_dados,
    )
    db.add(usuario)
    db.commit()
    db.refresh(usuario)
    return _logar("/medidas", usuario)


@router.get("/login")
def login_form(request: Request, usuario=Depends(usuario_opcional)):
    if usuario:
        return RedirectResponse("/painel", status_code=303)
    return templates.TemplateResponse(request, "login.html", {"erro": None, "email": ""})


@router.post("/login")
def login(request: Request, email: str = Form(""), senha: str = Form(""), db: Session = Depends(get_db)):
    usuario = buscar_usuario_por_email(db, email.strip())
    if not usuario or not verificar_senha(senha, usuario.senha_hash):
        return templates.TemplateResponse(
            request,
            "login.html",
            {"erro": "E-mail ou senha inválidos.", "email": email},
            status_code=401,
        )
    destino = "/painel" if usuario.medidas else "/medidas"
    return _logar(destino, usuario)


@router.post("/logout")
def logout():
    return _deslogar("/login?saiu=1")


@router.get("/conta")
def conta(request: Request, usuario: Usuario = Depends(usuario_logado)):
    return templates.TemplateResponse(request, "conta.html", {"usuario": usuario})


@router.get("/conta/excluir")
def excluir_conta_form(request: Request, usuario: Usuario = Depends(usuario_logado)):
    return templates.TemplateResponse(request, "excluir_conta.html", {"usuario": usuario, "erro": None})


@router.post("/conta/excluir")
def excluir_conta_post(
    request: Request,
    senha: str = Form(""),
    usuario: Usuario = Depends(usuario_logado),
    db: Session = Depends(get_db),
):
    if not verificar_senha(senha, usuario.senha_hash):
        return templates.TemplateResponse(
            request,
            "excluir_conta.html",
            {"usuario": usuario, "erro": "Senha incorreta."},
            status_code=401,
        )
    excluir_conta(db, usuario)
    return _deslogar("/?conta_excluida=1")
