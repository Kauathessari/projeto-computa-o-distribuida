# Projeto Distribuido Profissional

Aplicacao full stack para Computacao Distribuida, usando FastAPI, React, PostgreSQL, Redis, RabbitMQ, Celery, JWT, logs e Docker.

## Como executar

```bash
cp .env.example .env
docker compose up --build
```

Acessos:

- Frontend: http://localhost:5173
- Backend/API: http://localhost:8000
- Swagger: http://localhost:8000/docs
- RabbitMQ Management: http://localhost:15672

Usuario RabbitMQ padrao: `guest` / `guest`.

## O que o projeto demonstra

- API REST em Python com FastAPI.
- Cliente React separado do servidor.
- PostgreSQL para persistencia.
- Redis como cache distribuido.
- RabbitMQ como broker de mensageria.
- Celery como worker assincrono.
- Autenticacao JWT.
- Logs estruturados.
- Docker Compose com todos os servicos.

## Fluxo da aplicacao

1. Usuario cria conta e faz login.
2. Frontend recebe token JWT.
3. Usuario cria tarefas.
4. API salva no PostgreSQL.
5. API limpa cache do Redis.
6. API envia processamento para RabbitMQ via Celery.
7. Worker Celery processa a tarefa e atualiza o status.
8. Dashboard consulta dados agregados com cache Redis.

## Enunciado atendido

- Servidor Python: FastAPI.
- Cliente HTML/CSS/JS: React.
- API REST: rotas autenticadas para usuarios, tarefas e dashboard.
- Redis: cache distribuido de listagem/dashboard.
- RabbitMQ: mensageria via Celery.
- Separacao servidor/cliente: backend e frontend em servicos diferentes.
