from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.service.blog_service import BlogService
from app.schema.blog_schema import BlogCreate, BlogUpdate, BlogOut


from app.database import get_db


router = APIRouter(prefix="/blogs")



def service_dep(db: Session = Depends(get_db)) -> BlogService:
    return BlogService(db)

@router.post("", response_model=BlogOut, status_code=status.HTTP_201_CREATED)
def create_blog(payload: BlogCreate, svc: BlogService = Depends(service_dep), user_id = 1):
    return svc.create_blog(payload, user_id=user_id)


@router.get("", response_model=list[BlogOut])
def list_blogs(svc: BlogService = Depends(service_dep)):
    return svc.list_blogs()


@router.get("/{blog_id}", response_model=BlogOut)
def get_blog(blog_id: int, svc: BlogService = Depends(service_dep)):
    blog = svc.get_blog(blog_id)
    if not blog:
        raise HTTPException(status_code=404, detail=f"Blog {blog_id} not found")
    return blog

@router.delete("/{blog_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_blog(blog_id: int, svc: BlogService = Depends(service_dep)):
    ok = svc.delete_blog(blog_id)
    if not ok:
        raise HTTPException(status_code=404, detail=f"Blog {blog_id} not found")
    return




@router.put("/{blog_id}", response_model=BlogOut)
def update_blog(blog_id: int, payload: BlogUpdate, svc: BlogService = Depends(service_dep)):
    blog = svc.update_blog(blog_id, payload)
    if not blog:
        raise HTTPException(status_code=404, detail=f"Blog {blog_id} not found")
    return blog


