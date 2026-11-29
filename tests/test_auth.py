from tests.conftest import cadastrar


def test_cadastro_cria_conta_e_leva_para_medidas(client):
    resposta = cadastrar(client)
    assert resposta.status_code == 303
    assert resposta.headers["location"] == "/medidas"
    assert "fitto_session" in resposta.cookies


def test_cadastro_com_email_repetido(client):
    cadastrar(client)
    client.cookies.clear()
    resposta = cadastrar(client)
    assert resposta.status_code == 422
    assert "Já existe uma conta com este e-mail" in resposta.text


def test_cadastro_exige_senha_minima_e_termos(client):
    resposta = client.post(
        "/cadastro",
        data={"nome": "Ana", "email": "ana@email.com", "senha": "123", "confirmar_senha": "123"},
    )
    assert resposta.status_code == 422
    assert "8 a 72 caracteres" in resposta.text
    assert "aceitar os termos" in resposta.text


def test_senha_nao_fica_salva_em_texto(client):
    from app.database import SessionLocal
    from app.models import Usuario

    cadastrar(client, senha="minhasenha")
    with SessionLocal() as db:
        usuario = db.query(Usuario).first()
        assert usuario.senha_hash != "minhasenha"
        assert usuario.senha_hash.startswith("$2")


def test_login_com_dados_corretos(client):
    cadastrar(client)
    client.cookies.clear()
    resposta = client.post(
        "/login", data={"email": "carina@email.com", "senha": "senha1234"}, follow_redirects=False
    )
    assert resposta.status_code == 303


def test_login_errado_nao_diz_qual_campo(client):
    cadastrar(client)
    client.cookies.clear()
    resposta = client.post("/login", data={"email": "carina@email.com", "senha": "errada123"})
    assert resposta.status_code == 401
    assert "E-mail ou senha inválidos." in resposta.text
    resposta = client.post("/login", data={"email": "nao@existe.com", "senha": "senha1234"})
    assert "E-mail ou senha inválidos." in resposta.text


def test_logout_bloqueia_o_painel(logado):
    resposta = logado.post("/logout", follow_redirects=False)
    assert resposta.headers["location"].startswith("/login")
    logado.cookies.clear()
    resposta = logado.get("/painel", follow_redirects=False)
    assert resposta.headers["location"] == "/login"


def test_paginas_privadas_pedem_login(client):
    for url in ["/painel", "/medidas", "/conta", "/codigo/novo", "/conta/excluir"]:
        resposta = client.get(url, follow_redirects=False)
        assert resposta.status_code == 303
        assert resposta.headers["location"] == "/login"
