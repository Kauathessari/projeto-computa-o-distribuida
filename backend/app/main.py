from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.routes import auth, dashboard, health, tasks
from app.core.config import settings
from app.core.logging import configure_logging
from app.db.session import Base, engine

configure_logging()
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Projeto Distribuido Profissional",
    version="1.0.0",
    description="API REST com PostgreSQL, Redis, RabbitMQ, Celery e JWT.",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(health.router, prefix="/health", tags=["health"])
app.include_router(auth.router, prefix="/auth", tags=["auth"])
app.include_router(tasks.router, prefix="/tasks", tags=["tasks"])
app.include_router(dashboard.router, prefix="/dashboard", tags=["dashboard"])
