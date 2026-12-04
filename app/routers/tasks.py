from fastapi import APIRouter, HTTPException
from typing import Literal


from app.schemas.tasks import TaskCreate, TaskResponse, TaskUpdate
from app.repositories import tasks


router = APIRouter(prefix="/api/v1/tasks", tags=["Tasks"])

@router.post("", status_code=201, response_model=TaskResponse)
def create_task(task_data: TaskCreate):
    task = tasks.create_task(task_data)

    return task


@router.get("", response_model=list[TaskResponse])
def get_all_tasks(status: Literal["pending", "completed"] | None=None):

    return tasks.get_all_tasks(status=status)


@router.get("/{task_id}", response_model=TaskResponse)
def get_task_by_id(task_id: int):

    task = tasks.get_task_by_id(task_id)

    if task is None:
        raise HTTPException(status_code=404, detail="Task not found")

    return task


@router.patch("/{task_id}", response_model=TaskResponse)
def update_task(task_id: int, task_data: TaskUpdate):

    result = tasks.update_task(task_id, task_data)

    if result is None:
        raise HTTPException(status_code=404, detail="Task not found")

    return result


@router.delete("/{task_id}", status_code=204)
def delete_task(task_id: int):

    result = tasks.delete_task(task_id)

    if result == False:
        raise HTTPException(status_code=404, detail="Task not found")


