from fastapi import FastAPI
from app.routers.health import router as health_router
from app.routers.tasks import router as task_router

app = FastAPI(title="Task Manager API")

app.include_router(health_router)
app.include_router(task_router)



