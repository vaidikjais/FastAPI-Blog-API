from __future__ import annotations
from pydantic import BaseModel
from typing import List, TYPE_CHECKING

if TYPE_CHECKING:
    from app.schema.blog_schema import BlogBase


class UserCreate(BaseModel):
    name: str
    email: str
    password: str


class UserOut(BaseModel):
    name: str
    email: str

    class Config:
        from_attributes = True


class ShowUser(BaseModel):
    name: str
    email: str
    blogs: List["BlogBase"]

    class Config:
        from_attributes = True



# Ensure forward references can be resolved at runtime during model rebuild
from app.schema.blog_schema import BlogBase  # noqa: F401
