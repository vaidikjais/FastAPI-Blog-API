from sqlalchemy.orm import Session

from app.model.blog_model import Blog
from app.schema.blog_schema import BlogCreate, BlogUpdate


class BlogRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, data: BlogCreate, user_id: int | None = None) -> Blog:
        blog = Blog(title=data.title, body=data.body)
        if user_id is not None:
            blog.user_id = user_id
        self.db.add(blog)
        self.db.commit()
        self.db.refresh(blog)
        return blog

    def get_all(self) -> list[Blog]:
        return self.db.query(Blog).all()

    def get_by_id(self, blog_id: int) -> Blog | None:
        return self.db.query(Blog).filter(Blog.id == blog_id).first()

    def delete(self, blog_id: int) -> bool:
        obj = self.db.query(Blog).filter(Blog.id == blog_id).first()
        if not obj:
            return False
        self.db.delete(obj)
        self.db.commit()
        return True

    def update(self, blog_id: int, data: BlogUpdate) -> Blog | None:
        obj = self.get_by_id(blog_id)
        if not obj:
            return None
        if data.title is not None:
            obj.title = data.title
        if data.body is not None:
            obj.body = data.body
        self.db.commit()
        self.db.refresh(obj)
        return obj


