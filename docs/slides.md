# Roteiro de Apresentacao

## 1. Titulo

Sistema Distribuido de Gestao de Tarefas.

Tecnologias: FastAPI, React, PostgreSQL, Redis, RabbitMQ, Celery e Docker.

## 2. Problema

Aplicacoes modernas precisam separar interface, regras de negocio, persistencia, cache e processamento assincrono.

## 3. Arquitetura

Frontend React chama a API FastAPI. A API autentica com JWT, persiste no PostgreSQL, usa Redis para cache e envia tarefas para RabbitMQ. O Celery consome mensagens e processa em segundo plano.

## 4. Conceitos distribuidos

- API REST: comunicacao cliente-servidor.
- Redis: cache distribuido para reduzir consultas repetidas.
- RabbitMQ: fila de mensagens entre API e worker.
- Celery: processamento assincrono desacoplado.

## 5. Backend

O backend organiza rotas, modelos, schemas e servicos. A autenticacao protege os endpoints e os logs ajudam a rastrear a execucao.

## 6. Frontend

O React oferece login, cadastro, criacao de tarefas, dashboard e listagem de tarefas com status.

## 7. Demonstracao

1. Subir `docker compose up --build`.
2. Abrir o frontend.
3. Criar usuario.
4. Criar tarefa.
5. Mostrar status pendente/processando/concluido.
6. Abrir logs do worker.
7. Abrir Swagger.

## 8. Concorrencia e mensageria

A API nao bloqueia enquanto a tarefa e processada. Ela registra a tarefa e delega o trabalho pesado ao worker por uma fila RabbitMQ.

## 9. Conclusao

O projeto atende ao enunciado e demonstra uma arquitetura proxima de aplicacoes profissionais.
