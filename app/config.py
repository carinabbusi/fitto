import os
import secrets

# sem SECRET_KEY no ambiente, gera uma chave aleatória (só para desenvolvimento)
SECRET_KEY = os.getenv("SECRET_KEY") or secrets.token_urlsafe(32)
ALGORITHM = "HS256"
TOKEN_EXPIRA_DIAS = 7
COOKIE_NAME = "fitto_session"
COOKIE_SECURE = os.getenv("COOKIE_SECURE", "false").lower() == "true"
