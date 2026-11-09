<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/img/logo-branco.png">
    <img src="docs/img/logo.png" alt="Fitto" width="260">
  </picture>
</p>

<p align="center"><b>Seu tamanho certo, em qualquer loja.</b></p>

Fitto é um sistema de medidas pessoais. A consumidora cadastra uma única vez suas medidas (busto, tórax, cintura, quadril, coxa e número de calçado) e recebe um **código de acesso**. Qualquer loja online pode consultar essas medidas pelo código, por meio de uma **API REST**, e sugerir o tamanho certo.

Projeto da Disciplina Integradora de Desenvolvimento de Projetos, curso de Análise e Desenvolvimento de Sistemas (PUCRS Online).

## Status

| Fase | Conteúdo | Status |
|---|---|---|
| Fase 1 | Modelagem: requisitos, user stories, EAP, roadmap, tecnologias, protótipos e banco de dados | ✅ Entregue |
| Fase 2 | Desenvolvimento das funcionalidades | 🔜 |

## Funcionalidades

- Cadastro, login e logout de consumidoras
- Cadastro, visualização, edição e exclusão das medidas
- Geração de código de acesso único (e troca do código)
- Silhueta 2D gerada a partir das medidas
- API pública `GET /api/v1/medidas/{codigo}` para lojistas, com documentação Swagger
- Exclusão definitiva da conta e dos dados (LGPD)

## Tecnologias

| Camada | Tecnologia |
|---|---|
| Frontend | HTML5, CSS3, JavaScript, templates Jinja2, SVG |
| Backend | Python 3.12, FastAPI, SQLAlchemy, Pydantic |
| Segurança | bcrypt (hash de senha), JWT em cookie HttpOnly, HTTPS |
| Banco de dados | PostgreSQL (produção), SQLite (desenvolvimento) |
| Arquitetura | Monolito em camadas, API REST versionada |
| Qualidade e deploy | pytest, GitHub Actions, Render |

## Estrutura do repositório

```
fitto/
├── app/
│   ├── main.py          # ponto de entrada da aplicação FastAPI
│   ├── database.py      # conexão com o banco
│   ├── models.py        # tabelas (usuarios, medidas, codigos_acesso, consultas_api)
│   ├── routers/         # rotas: auth, medidas, api pública (Fase 2)
│   ├── templates/       # páginas HTML (Fase 2)
│   └── static/          # CSS, JS e imagens (Fase 2)
├── docs/                # documentação da Fase 1 (EAP, roadmap, banco, telas)
├── tests/               # testes automatizados
└── requirements.txt
```

## Como rodar localmente

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Abra http://127.0.0.1:8000 e a documentação da API em http://127.0.0.1:8000/docs.

## Documentação da Fase 1

- [Requisitos e User Stories](docs/requisitos-e-user-stories.md)
- [EAP](docs/img/eap.png) · [Roadmap](docs/img/roadmap.png) · [Modelo do banco](docs/img/er.png)
- [Protótipo no Figma](https://www.figma.com/design/glQb2EDrfOHCDmRJSq0SWf/Fitto)

## Telas

| Boas-vindas | Login | Painel | Excluir |
|---|---|---|---|
| <img src="docs/img/telas/01-boas-vindas.png" width="180"> | <img src="docs/img/telas/03-login.png" width="180"> | <img src="docs/img/telas/05-painel.png" width="180"> | <img src="docs/img/telas/06-excluir.png" width="180"> |

<img src="docs/img/telas/07-portal-lojista.png" alt="Portal do lojista" width="720">

## Evolução futura

- Sugestão automática de tamanho (P/M/G) a partir da tabela de cada loja
- Provador virtual com IA, vestindo peças do catálogo em um manequim gerado pelas medidas
- Dashboard com estatísticas anônimas de medidas (somente com consentimento)

## Autora

Carina · [github.com/carinabbusi](https://github.com/carinabbusi)
