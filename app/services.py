import secrets
from datetime import datetime, timezone

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models import CodigoAcesso, ConsultaApi, Medidas, Usuario
from app.schemas import MedidasIn

# sem 0, O, 1, I e L para evitar confusão na hora de digitar
ALFABETO = "ABCDEFGHJKMNPQRSTUVWXYZ23456789"
TAMANHO_CODIGO = 8


def novo_codigo_unico(db: Session) -> str:
    while True:
        codigo = "".join(secrets.choice(ALFABETO) for _ in range(TAMANHO_CODIGO))
        existe = db.scalar(select(CodigoAcesso.id).where(CodigoAcesso.codigo == codigo))
        if not existe:
            return codigo


def codigo_ativo(medidas: Medidas | None) -> CodigoAcesso | None:
    if medidas is None:
        return None
    return next((c for c in medidas.codigos if c.ativo), None)


def buscar_usuario_por_email(db: Session, email: str) -> Usuario | None:
    return db.scalar(select(Usuario).where(Usuario.email == email.lower()))


def salvar_medidas(db: Session, usuario: Usuario, dados: MedidasIn) -> Medidas:
    medidas = usuario.medidas
    if medidas is None:
        medidas = Medidas(usuario_id=usuario.id, **dados.model_dump())
        db.add(medidas)
        db.flush()
        db.add(CodigoAcesso(medidas_id=medidas.id, codigo=novo_codigo_unico(db)))
    else:
        for campo, valor in dados.model_dump().items():
            setattr(medidas, campo, valor)
        medidas.atualizado_em = datetime.now(timezone.utc)
    db.commit()
    db.refresh(medidas)
    return medidas


def gerar_novo_codigo(db: Session, medidas: Medidas) -> CodigoAcesso:
    agora = datetime.now(timezone.utc)
    for c in medidas.codigos:
        if c.ativo:
            c.ativo = False
            c.revogado_em = agora
    novo = CodigoAcesso(medidas_id=medidas.id, codigo=novo_codigo_unico(db))
    db.add(novo)
    db.commit()
    db.refresh(novo)
    return novo


def excluir_medidas(db: Session, usuario: Usuario) -> None:
    if usuario.medidas is not None:
        db.delete(usuario.medidas)
        db.commit()


def excluir_conta(db: Session, usuario: Usuario) -> None:
    db.delete(usuario)
    db.commit()


def consultar_por_codigo(db: Session, codigo: str, origem: str | None) -> CodigoAcesso | None:
    registro = db.scalar(
        select(CodigoAcesso).where(CodigoAcesso.codigo == codigo.upper(), CodigoAcesso.ativo.is_(True))
    )
    if registro is None:
        return None
    db.add(ConsultaApi(codigo_id=registro.id, origem=(origem or "")[:255] or None))
    db.commit()
    return registro
