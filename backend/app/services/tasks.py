import logging

from sqlalchemy.orm import Session

from app.models.task import Task, TaskStatus
from app.models.user import User
from app.services.cache import delete_pattern
from app.worker import process_task

logger = logging.getLogger(__name__)


def create_task(db: Session, owner: User, title: str, description: str) -> Task:
    task = Task(title=title, description=description, owner_id=owner.id)
    db.add(task)
    db.commit()
    db.refresh(task)

    delete_pattern(f"user:{owner.id}:*")
    process_task.delay(task.id)
    logger.info("Task %s criada e enviada para a fila", task.id)
    return task


def list_tasks(db: Session, owner: User) -> list[Task]:
    return (
        db.query(Task)
        .filter(Task.owner_id == owner.id)
        .order_by(Task.created_at.desc())
        .all()
    )


def build_dashboard(db: Session, owner: User) -> dict[str, int | str]:
    rows = db.query(Task.status).filter(Task.owner_id == owner.id).all()
    statuses = [row[0] for row in rows]
    return {
        "total": len(statuses),
        "pending": statuses.count(TaskStatus.pending.value),
        "processing": statuses.count(TaskStatus.processing.value),
        "done": statuses.count(TaskStatus.done.value),
        "failed": statuses.count(TaskStatus.failed.value),
        "source": "database",
    }
