from fastapi import FastAPI

from app.routes.todos import router

app = FastAPI()
app.include_router(router, prefix="/todos")
