# Arquitetura do Projeto

```text
Usuario
  |
  v
Frontend React
  |
  | HTTP + JWT
  v
FastAPI
  |---------------------> PostgreSQL
  |                         persistencia
  |
  |---------------------> Redis
  |                         cache de dashboard/listagem
  |
  | publica mensagem
  v
RabbitMQ
  |
  v
Celery Worker
  |
  | atualiza status
  v
PostgreSQL
```

## Responsabilidades

- Frontend: interface, autenticacao no navegador e chamadas HTTP.
- FastAPI: regras de negocio, seguranca JWT, API REST e integracao com servicos.
- PostgreSQL: estado permanente da aplicacao.
- Redis: respostas temporarias para reduzir carga no banco.
- RabbitMQ: desacoplamento entre API e processamento em segundo plano.
- Celery: execucao assincrona das tarefas.

## Pontos para defender na apresentacao

- A separacao entre cliente e servidor esta clara.
- A API responde rapido porque o processamento pesado vai para uma fila.
- Redis evita consultas repetidas ao banco.
- RabbitMQ garante comunicacao assicrona entre processos.
- Docker Compose torna a execucao reproduzivel.
