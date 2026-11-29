import os

os.environ["DATABASE_URL"] = "sqlite:///./teste.db"

import pytest  # noqa: E402
from fastapi.testclient import TestClient  # noqa: E402

from app.database import Base, engine  # noqa: E402
from app.main import app  # noqa: E402

MEDIDAS = {
    "busto_cm": "92",
    "torax_cm": "88",
    "cintura_cm": "70",
    "quadril_cm": "100",
    "coxa_cm": "56",
    "numero_calcado": "37",
}


@pytest.fixture(autouse=True)
def banco_limpo():
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)
    yield


@pytest.fixture
def client():
    return TestClient(app)


def cadastrar(client, email="carina@email.com", senha="senha1234"):
    return client.post(
        "/cadastro",
        data={
            "nome": "Carina Silva",
            "email": email,
            "senha": senha,
            "confirmar_senha": senha,
            "termos": "true",
        },
        follow_redirects=False,
    )


@pytest.fixture
def logado(client):
    cadastrar(client)
    return client


@pytest.fixture
def com_medidas(logado):
    logado.post("/medidas", data=MEDIDAS, follow_redirects=False)
    return logado


def codigo_atual(client):
    from bs4 import BeautifulSoup

    html = client.get("/painel").text
    return BeautifulSoup(html, "html.parser").select_one("#codigo").text.strip()


def pytest_sessionfinish(session, exitstatus):
    engine.dispose()
    if os.path.exists("teste.db"):
        os.remove("teste.db")
