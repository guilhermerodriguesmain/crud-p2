```markdown
# CRUD de Tarefas com FastAPI e PostgreSQL

## O que é

Uma API simples de CRUD (criar, listar, atualizar e deletar tarefas) usando FastAPI e PostgreSQL.

## Pra que serve

Praticar:
- criação de API
- conexão com banco de dados
- uso de Docker

---

## Tecnologias

- Python
- FastAPI
- SQLAlchemy
- PostgreSQL
- Docker

---

## Estrutura

```

.
├── main.py
├── models.py
├── schemas.py
├── database.py
├── docker-compose.yml
├── requirements.txt
└── .env

```

---

## O que você precisa fazer

### 1. Clonar o projeto

```

git clone https://github.com/guilhermerodriguesmain/crud-p2.git
cd crud-p2

```

---

### 2. Criar o `.env`

Na raiz do projeto:

```

DATABASE_URL=postgresql://usuario:senha123@localhost:5433/meubanco

```

---

### 3. Subir o banco (OBRIGATÓRIO)

Antes de rodar a API:

```

docker compose up -d

```

Verificar se está rodando:

```

docker ps

```

Se o banco não estiver rodando, a API não funciona.

---

### 4. Criar e ativar ambiente virtual

```

python -m venv venv

```

Windows:

```

venv\Scripts\activate

```

---

### 5. Instalar dependências

```

pip install -r requirements.txt

```

---

### 6. Rodar a API

```

uvicorn main:app --reload

```

---

## Acessar

API:

```

[http://127.0.0.1:8000]

```

Swagger (testar rotas):

```

[http://127.0.0.1:8000/docs]

```

---

## Comando útil (banco)

Entrar no PostgreSQL:

```

docker exec -it fastapi_db psql -U usuario -d meubanco

```

---

## Resumo rápido

1. clonar projeto  
2. criar `.env`  
3. subir docker (`docker compose up -d`)  
4. criar venv  
5. instalar dependências  
6. rodar `uvicorn`  
7. acessar `/docs`

---

## Autor

Guilherme Rodrigues
```
