from fastapi import FastAPI
from app.routers.health import router

app = FastAPI(title="Task Manager API")

app.include_router(router)



