import logging
import time

from celery import Celery

from app.core.config import settings
from app.core.logging import configure_logging
from app.db.session import SessionLocal
from app.models.task import Task, TaskStatus
from app.services.cache import delete_pattern

configure_logging()
logger = logging.getLogger(__name__)

celery_app = Celery(
    "distributed_app",
    broker=settings.rabbitmq_url,
    backend=settings.redis_url,
)


@celery_app.task(name="app.worker.process_task")
def process_task(task_id: int) -> dict[str, str | int]:
    db = SessionLocal()
    try:
        task = db.get(Task, task_id)
        if not task:
            logger.warning("Task %s nao encontrada", task_id)
            return {"task_id": task_id, "status": "not_found"}

        task.status = TaskStatus.processing.value
        db.commit()
        delete_pattern(f"user:{task.owner_id}:*")

        time.sleep(2)

        task.status = TaskStatus.done.value
        task.result = f"Tarefa '{task.title}' processada com sucesso pelo worker Celery."
        db.commit()
        delete_pattern(f"user:{task.owner_id}:*")
        logger.info("Task %s processada com sucesso", task_id)
        return {"task_id": task_id, "status": task.status}
    except Exception:
        logger.exception("Erro ao processar task %s", task_id)
        task = db.get(Task, task_id)
        if task:
            task.status = TaskStatus.failed.value
            db.commit()
            delete_pattern(f"user:{task.owner_id}:*")
        raise
    finally:
        db.close()
