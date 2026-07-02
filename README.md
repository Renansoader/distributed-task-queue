# Distributed Task Queue

API para enfileirar e processar tarefas em background, usando fila distribuída via Redis.

## Stack

- **FastAPI** — API REST
- **Redis** (Upstash) — armazenamento da fila
- **RQ (Redis Queue)** — processamento de tarefas em background

## Como funciona

1. Cliente envia uma tarefa via API (`POST /tasks`)
2. A tarefa é enfileirada no Redis
3. Um worker separado consome a fila e processa a tarefa de forma assíncrona
4. Cliente consulta o status/resultado a qualquer momento (`GET /tasks/{job_id}`)

Essa arquitetura desacopla o recebimento da requisição do processamento real — a API responde instantaneamente enquanto o trabalho pesado roda em segundo plano.

## Endpoints

| Método | Rota | Descrição |
|--------|------|-----------|
| POST | `/tasks` | Cria uma nova tarefa |
| GET | `/tasks/{job_id}` | Consulta status e resultado de uma tarefa |
| GET | `/tasks` | Lista todas as tarefas na fila |
| POST | `/tasks/erro` | Endpoint de teste para simular falha |

## Rodando localmente

```bash
python -m venv venv
venv\Scripts\activate
pip install fastapi uvicorn redis rq python-dotenv
```

Crie um `.env` com sua conexão Redis:

Em um terminal, suba a API:
```bash
uvicorn main:app --reload
```

Em outro terminal, suba o worker:
```bash
python start_worker.py
```

Documentação interativa disponível em `http://127.0.0.1:8000/docs`.

## Aprendizados

Projeto construído para praticar processamento assíncrono, filas de mensagens e arquitetura desacoplada — conceitos usados em sistemas distribuídos de produção.
