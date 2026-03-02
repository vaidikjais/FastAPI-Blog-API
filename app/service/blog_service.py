from sqlalchemy.orm import Session
from app.repository.blog_repository import BlogRepository
from app.schema.blog_schema import BlogCreate, BlogUpdate
from app.model.blog_model import Blog

class BlogService:
    def __init__(self, db: Session):
        self.db = db
        self.repo = BlogRepository(db)

    def create_blog(self, payload: BlogCreate, user_id: int | None = None) -> Blog:
        return self.repo.create(payload, user_id=user_id)

    def list_blogs(self) -> list[Blog]:
        return self.repo.get_all()

    def get_blog(self, blog_id: int) -> Blog | None:
        return self.repo.get_by_id(blog_id)

    def delete_blog(self, blog_id: int) -> bool:
        return self.repo.delete(blog_id)

    def update_blog(self, blog_id: int, payload: BlogUpdate) -> Blog | None:
        return self.repo.update(blog_id, payload)

    # BlogService no longer handles users; use UserService instead
