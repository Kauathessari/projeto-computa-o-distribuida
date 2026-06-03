from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.api.deps import get_current_user
from app.db.session import get_db
from app.models.user import User
from app.schemas.task import TaskCreate, TaskRead
from app.services.cache import get_json, set_json
from app.services.tasks import create_task, list_tasks

router = APIRouter()


@router.get("", response_model=list[TaskRead])
def get_tasks(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> list:
    cache_key = f"user:{current_user.id}:tasks"
    cached = get_json(cache_key)
    if cached is not None:
        return cached

    tasks = list_tasks(db, current_user)
    payload = [TaskRead.model_validate(task).model_dump(mode="json") for task in tasks]
    set_json(cache_key, payload)
    return payload


@router.post("", response_model=TaskRead, status_code=201)
def post_task(
    payload: TaskCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    return create_task(db, current_user, payload.title, payload.description)
