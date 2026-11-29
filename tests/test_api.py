from tests.conftest import cadastrar, codigo_atual


def test_health(client):
    assert client.get("/health").json()["status"] == "ok"


def test_api_retorna_medidas_sem_dados_pessoais(com_medidas):
    codigo = codigo_atual(com_medidas)
    resposta = com_medidas.get(f"/api/v1/medidas/{codigo}")
    assert resposta.status_code == 200
    dados = resposta.json()
    assert dados["codigo"] == codigo
    assert dados["unidade"] == "cm"
    assert dados["medidas"] == {
        "busto": 92.0,
        "torax": 88.0,
        "cintura": 70.0,
        "quadril": 100.0,
        "coxa": 56.0,
        "calcado": 37,
    }
    texto = resposta.text.lower()
    assert "carina" not in texto and "email" not in texto


def test_api_aceita_codigo_em_minusculas(com_medidas):
    codigo = codigo_atual(com_medidas)
    assert com_medidas.get(f"/api/v1/medidas/{codigo.lower()}").status_code == 200


def test_api_codigo_inexistente(client):
    resposta = client.get("/api/v1/medidas/AAAAAAAA")
    assert resposta.status_code == 404
    assert resposta.json()["detail"] == "Código não encontrado"


def test_api_formato_invalido(client):
    assert client.get("/api/v1/medidas/ABC").status_code == 422


def test_consulta_fica_registrada(com_medidas):
    from app.database import SessionLocal
    from app.models import ConsultaApi

    codigo = codigo_atual(com_medidas)
    com_medidas.get(f"/api/v1/medidas/{codigo}", headers={"user-agent": "Loja Teste"})
    with SessionLocal() as db:
        consulta = db.query(ConsultaApi).first()
        assert consulta.origem == "Loja Teste"


def test_portal_do_lojista_testa_codigo(com_medidas):
    codigo = codigo_atual(com_medidas)
    pagina = com_medidas.get(f"/lojistas?codigo={codigo}")
    assert "Medidas da cliente" in pagina.text
    assert "Código não encontrado." in com_medidas.get("/lojistas?codigo=ZZZZZZZZ").text


def test_documentacao_e_swagger(client):
    assert "GET" in client.get("/lojistas/documentacao").text
    assert client.get("/docs").status_code == 200
    schema = client.get("/openapi.json").json()
    assert set(schema["paths"]) == {"/api/v1/medidas/{codigo}", "/health"}


def test_pagina_inexistente(client):
    assert client.get("/nao-existe").status_code == 404


def test_portal_tem_caminho_de_volta_para_o_app(client):
    assert "SOU CLIENTE" in client.get("/lojistas").text
    cadastrar(client)
    assert "VOLTAR AO APP" in client.get("/lojistas").text
    assert "VOLTAR AO APP" in client.get("/lojistas/documentacao").text
