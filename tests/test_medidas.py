from tests.conftest import MEDIDAS, codigo_atual


def test_cadastro_de_medidas_gera_codigo(com_medidas):
    painel = com_medidas.get("/painel")
    assert painel.status_code == 200
    assert "92 cm" in painel.text
    codigo = codigo_atual(com_medidas)
    assert len(codigo) == 8


def test_campo_vazio_impede_envio(logado):
    dados = dict(MEDIDAS, cintura_cm="")
    resposta = logado.post("/medidas", data=dados)
    assert resposta.status_code == 422
    assert "Campo obrigatório." in resposta.text


def test_valor_fora_da_faixa(logado):
    dados = dict(MEDIDAS, coxa_cm="5")
    resposta = logado.post("/medidas", data=dados)
    assert resposta.status_code == 422
    assert "Valor fora do esperado (30 a 90)." in resposta.text


def test_aceita_virgula_e_recusa_texto(logado):
    resposta = logado.post("/medidas", data=dict(MEDIDAS, busto_cm="92,5"), follow_redirects=False)
    assert resposta.status_code == 303
    resposta = logado.post("/medidas", data=dict(MEDIDAS, busto_cm="noventa"))
    assert "Use apenas números." in resposta.text


def test_editar_mantem_o_codigo(com_medidas):
    antes = codigo_atual(com_medidas)
    com_medidas.post("/medidas", data=dict(MEDIDAS, cintura_cm="72"))
    assert codigo_atual(com_medidas) == antes
    assert "72 cm" in com_medidas.get("/painel").text


def test_novo_codigo_invalida_o_anterior(com_medidas):
    antigo = codigo_atual(com_medidas)
    assert com_medidas.get("/codigo/novo").status_code == 200
    com_medidas.post("/codigo/novo")
    novo = codigo_atual(com_medidas)
    assert novo != antigo
    assert com_medidas.get(f"/api/v1/medidas/{antigo}").status_code == 404
    assert com_medidas.get(f"/api/v1/medidas/{novo}").status_code == 200


def test_excluir_medidas_desativa_o_codigo(com_medidas):
    codigo = codigo_atual(com_medidas)
    com_medidas.post("/medidas/excluir")
    assert com_medidas.get(f"/api/v1/medidas/{codigo}").status_code == 404
    assert com_medidas.get("/painel", follow_redirects=False).headers["location"] == "/medidas"


def test_excluir_conta_exige_senha_e_apaga_tudo(com_medidas):
    codigo = codigo_atual(com_medidas)
    resposta = com_medidas.post("/conta/excluir", data={"senha": "errada123"})
    assert resposta.status_code == 401
    resposta = com_medidas.post("/conta/excluir", data={"senha": "senha1234"}, follow_redirects=False)
    assert resposta.status_code == 303
    assert com_medidas.get(f"/api/v1/medidas/{codigo}").status_code == 404
    com_medidas.cookies.clear()
    login = com_medidas.post("/login", data={"email": "carina@email.com", "senha": "senha1234"})
    assert login.status_code == 401


def test_silhueta_aparece_no_painel(com_medidas):
    assert 'class="silhueta"' in com_medidas.get("/painel").text
