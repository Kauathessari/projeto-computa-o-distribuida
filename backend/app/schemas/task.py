from datetime import datetime

from pydantic import BaseModel, Field


class TaskCreate(BaseModel):
    title: str = Field(min_length=3, max_length=160)
    description: str = Field(min_length=5, max_length=2000)


class TaskRead(BaseModel):
    id: int
    title: str
    description: str
    status: str
    result: str | None
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}


class DashboardRead(BaseModel):
    total: int
    pending: int
    processing: int
    done: int
    failed: int
    source: str
