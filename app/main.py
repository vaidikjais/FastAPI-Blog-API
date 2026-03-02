from fastapi import FastAPI, Depends

from app.database import create_tables
from app.controller.blog_controller import router as blog_router
from app.controller.user_controller import router as user_router
from app.controller.auth_controller import router as auth_router
from app.schema.blog_schema import BlogOut
from app.schema.user_schema import ShowUser
from app.controller.auth_controller import get_current_user

app = FastAPI()

BlogOut.model_rebuild()
ShowUser.model_rebuild()

create_tables()

app.include_router(blog_router, dependencies=[Depends(get_current_user)])
app.include_router(user_router, dependencies=[Depends(get_current_user)])
app.include_router(auth_router)