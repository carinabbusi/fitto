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
| Fase 2 | Backend, frontend, testes, deploy e documentação da API | ✅ Entregue |

## Acesse online

| | |
|---|---|
| Aplicação | https://fitto-qi2g.onrender.com |
| Portal do lojista | https://fitto-qi2g.onrender.com/lojistas |
| Documentação da API | https://fitto-qi2g.onrender.com/lojistas/documentacao |
| Swagger | https://fitto-qi2g.onrender.com/docs |

O plano gratuito do Render desliga o servidor quando fica sem acesso, então a primeira abertura pode levar cerca de 1 minuto.

Exemplo de consulta:

```bash
curl https://fitto-qi2g.onrender.com/api/v1/medidas/SEUCODIGO
```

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
│   ├── main.py          # aplicação FastAPI
│   ├── config.py        # variáveis de ambiente
│   ├── database.py      # conexão com o banco
│   ├── models.py        # tabelas (usuarios, medidas, codigos_acesso, consultas_api)
│   ├── schemas.py       # validação das medidas e formato da API
│   ├── security.py      # hash de senha e sessão
│   ├── services.py      # regras de negócio
│   ├── silhueta.py      # silhueta em SVG
│   ├── routers/         # auth, medidas, api, paginas
│   ├── templates/       # páginas HTML
│   └── static/          # CSS, JS e imagens
├── docs/                # documentação e imagens
├── tests/               # testes automatizados (pytest)
├── render.yaml          # deploy no Render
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

Sem a variável `DATABASE_URL`, o sistema usa SQLite local. Em produção, o Render informa a URL do PostgreSQL.

## Testes

```bash
pytest
```

Os testes rodam no GitHub Actions a cada push.

## Documentação

- [Requisitos e User Stories](docs/requisitos-e-user-stories.md)
- [EAP](docs/img/eap.png) · [Roadmap planejado x realizado](docs/img/roadmap.png) · [Modelo do banco](docs/img/er.png)
- [Protótipo no Figma](https://www.figma.com/design/glQb2EDrfOHCDmRJSq0SWf/Fitto)

## Telas

| Criar conta | Medidas | Painel | Minha conta |
|---|---|---|---|
| <img src="docs/img/app/02-criar-conta.png" width="180"> | <img src="docs/img/app/04-medidas.png" width="180"> | <img src="docs/img/app/05-painel.png" width="180"> | <img src="docs/img/app/07-conta.png" width="180"> |

| Editar medidas | Novo código | Excluir conta |
|---|---|---|
| <img src="docs/img/app/08-editar-medidas.png" width="180"> | <img src="docs/img/app/09-novo-codigo.png" width="180"> | <img src="docs/img/app/10-excluir-conta.png" width="180"> |

<img src="docs/img/app/11-lojista.png" alt="Portal do lojista" width="720">

<img src="docs/img/app/12-doc-topo.png" alt="Documentação da API" width="720">

## Evolução futura

- Sugestão automática de tamanho (P/M/G) a partir da tabela de cada loja
- Provador virtual com IA, vestindo peças do catálogo em um manequim gerado pelas medidas
- Dashboard com estatísticas anônimas de medidas (somente com consentimento)

## Autora

Carina Freitas Busi · [github.com/carinabbusi](https://github.com/carinabbusi)
