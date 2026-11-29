import os

SECRET_KEY = os.getenv("SECRET_KEY", "chave-local-de-desenvolvimento-fitto-2026")
ALGORITHM = "HS256"
TOKEN_EXPIRA_DIAS = 7
COOKIE_NAME = "fitto_session"
COOKIE_SECURE = os.getenv("COOKIE_SECURE", "false").lower() == "true"
