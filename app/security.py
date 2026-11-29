from datetime import datetime, timedelta, timezone

import bcrypt
import jwt
from fastapi import Depends, Request
from sqlalchemy.orm import Session

from app.config import ALGORITHM, COOKIE_NAME, SECRET_KEY, TOKEN_EXPIRA_DIAS
from app.database import get_db
from app.models import Usuario


class LoginNecessario(Exception):
    pass


def gerar_hash(senha: str) -> str:
    return bcrypt.hashpw(senha.encode(), bcrypt.gensalt()).decode()


def verificar_senha(senha: str, senha_hash: str) -> bool:
    try:
        return bcrypt.checkpw(senha.encode(), senha_hash.encode())
    except ValueError:
        return False


def criar_token(usuario_id: int) -> str:
    expira = datetime.now(timezone.utc) + timedelta(days=TOKEN_EXPIRA_DIAS)
    return jwt.encode({"sub": str(usuario_id), "exp": expira}, SECRET_KEY, algorithm=ALGORITHM)


def ler_token(token: str) -> int | None:
    try:
        dados = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        return int(dados["sub"])
    except (jwt.PyJWTError, KeyError, ValueError):
        return None


def usuario_opcional(request: Request, db: Session = Depends(get_db)) -> Usuario | None:
    token = request.cookies.get(COOKIE_NAME)
    if not token:
        return None
    usuario_id = ler_token(token)
    if usuario_id is None:
        return None
    return db.get(Usuario, usuario_id)


def usuario_logado(usuario: Usuario | None = Depends(usuario_opcional)) -> Usuario:
    if usuario is None:
        raise LoginNecessario()
    return usuario
