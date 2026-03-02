from __future__ import annotations
from pydantic import BaseModel
from typing import TYPE_CHECKING, Optional

if TYPE_CHECKING:
    from app.schema.user_schema import ShowUser


class BlogBase(BaseModel):
    title: str
    body: str


class BlogCreate(BlogBase):
    pass


class BlogUpdate(BaseModel):
    title: str | None = None
    body: str | None = None


class BlogOut(BlogBase):
    id: int
    creator: Optional["ShowUser"]

    class Config:
        from_attributes = True


