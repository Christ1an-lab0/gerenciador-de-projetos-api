# Gerenciador de Projetos API

API REST desenvolvida com **Python e FastAPI** para gerenciamento de projetos e tarefas, com autenticação JWT, controle de permissões e persistência de dados em PostgreSQL.

Projeto desenvolvido como parte dos meus estudos em Engenharia de Software, aplicando conceitos de desenvolvimento backend, organização de código, modelagem de dados, segurança e construção de APIs.

## Tecnologias utilizadas

- **Python** — linguagem principal.
- **FastAPI** — construção da API REST.
- **PostgreSQL** — banco de dados relacional.
- **SQLAlchemy 2.x** — ORM e mapeamento das entidades.
- **Pydantic** — validação e estruturação dos dados.
- **Pydantic Settings** — gerenciamento das configurações.
- **python-jose** — codificação e validação dos tokens JWT.
- **pwdlib** — hash e verificação de senhas.
- **Uvicorn** — servidor ASGI.

## Funcionalidades

### Gerenciamento de projetos
- Cadastro e consulta de projetos.
- Atualização e cancelamento de projetos.
- Controle de status dos projetos.
- Cálculo do progresso com base nas tarefas.

### Gerenciamento de tarefas
- Cadastro de tarefas vinculadas a projetos.
- Consulta de tarefas por projeto.
- Atualização parcial de informações.
- Conclusão e exclusão de tarefas.

### Gerenciamento de usuários
- Cadastro e consulta de usuários.
- Controle de usuários ativos.
- Controle de permissões de administrador.

### Autenticação e segurança
- Autenticação por e-mail e senha.
- Armazenamento de senhas utilizando hash.
- Autenticação baseada em JWT.
- Separação entre Access Token e Refresh Token.
- Controle de acesso conforme o nível de permissão.
- Validação de dados com Pydantic.

## Regras de acesso

| Operação | Permissão |
|---|---|
| Consultar projetos | Usuário autenticado |
| Consultar tarefas | Usuário autenticado |
| Atualizar tarefas | Usuário autenticado |
| Criar projetos | Administrador |
| Cancelar projetos | Administrador |
| Excluir tarefas | Administrador |
| Consultar usuários | Administrador |
| Excluir usuários | Administrador |
| Alterar permissões de administrador | Administrador |
| Cadastrar usuários | Público |

## Estrutura do projeto

```text
Gerenciador de Projetos API/
│
├── app/
│   ├── infra/
│   │   └── database/
│   │       ├── database.py
│   │       ├── init_db.py
│   │       └── models.py
│   │
│   ├── routes/
│   │   ├── projeto.py
│   │   └── usuario.py
│   │
│   ├── config.py
│   ├── crud.py
│   ├── main.py
│   ├── schemas.py
│   └── security.py
│
├── .env.example
├── .gitignore
└── requirements.txt
```

### Organização

- `routes/`: endpoints de usuários, projetos e tarefas.
- `infra/database/`: conexão com o banco, inicialização e modelos.
- `crud.py`: operações de criação, consulta, atualização e exclusão.
- `schemas.py`: validação dos dados e estrutura das respostas.
- `security.py`: hash de senhas, autenticação e gerenciamento de tokens.
- `config.py`: configurações da aplicação.
- `main.py`: inicialização da API e registro das rotas.

## Modelagem de dados

O banco de dados possui três entidades principais:

**Usuários**
- Identificação, e-mail, nome e sobrenome.
- Senha armazenada em formato de hash.
- Controle de conta ativa e permissão de administrador.
- Restrição de unicidade para o e-mail.

**Projetos**
- Nome, descrição e período de execução.
- Controle de andamento, conclusão e cancelamento.

**Tarefas**
- Nome, responsável e descrição.
- Controle de andamento e conclusão.
- Relacionamento com projetos por chave estrangeira.

Um projeto pode possuir várias tarefas, utilizando um relacionamento um-para-muitos no SQLAlchemy.

## Configuração e execução

### Pré-requisitos

- Python.
- PostgreSQL.
- Banco de dados criado no PostgreSQL.

### Instalação

```bash
git clone https://github.com/Christ1an-lab0/gerenciador-de-projetos-api.git

cd gerenciador-de-projetos-api

python -m venv venv

venv\Scripts\activate

pip install -r requirements.txt
```

### Variáveis de ambiente

Crie um arquivo `.env` na raiz do projeto, utilizando o `.env.example` como referência.

```env
DATABASE_URL=postgresql+psycopg2://seu_usuario:sua_senha@localhost:5432/nome_do_banco

SECRET_KEY=sua_chave_secreta
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=300
REFRESH_TOKEN_EXPIRE_MINUTES=8640
```

### Executar a aplicação

```bash
uvicorn app.main:app --reload
```

A API estará disponível em:

`http://127.0.0.1:8000`

## Documentação interativa

- **Swagger UI:** http://127.0.0.1:8000/docs
- **ReDoc:** http://127.0.0.1:8000/redoc

## Aprendizados e conhecimentos aplicados

- Desenvolvimento de APIs REST.
- Organização de aplicações backend.
- Programação orientada a objetos.
- Modelagem de dados relacionais.
- SQLAlchemy e operações CRUD.
- Validação de dados e regras de negócio.
- Autenticação e autorização com JWT.
- Hash e segurança de senhas.
- Tratamento de erros e códigos HTTP.
- Configuração de ambientes e variáveis de ambiente.

## Status do projeto

Projeto desenvolvido para fins de estudo e portfólio, com funcionalidades principais implementadas e testadas manualmente.

---

Desenvolvido como parte da minha jornada de aprendizado em Engenharia de Software.