from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.api.deps import get_current_user
from app.db.session import get_db
from app.models.user import User
from app.schemas.task import DashboardRead
from app.services.cache import get_json, set_json
from app.services.tasks import build_dashboard

router = APIRouter()


@router.get("", response_model=DashboardRead)
def dashboard(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> dict:
    cache_key = f"user:{current_user.id}:dashboard"
    cached = get_json(cache_key)
    if cached is not None:
        cached["source"] = "redis"
        return cached

    payload = build_dashboard(db, current_user)
    set_json(cache_key, payload, ttl_seconds=20)
    return payload
