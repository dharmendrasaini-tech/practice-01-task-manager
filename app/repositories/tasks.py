from app.schemas.tasks import TaskCreate, TaskUpdate, TaskResponse

_tasks = {}
_next_task_id = 1


def create_task(task_data: TaskCreate):

    global _next_task_id

    task = {
        "id": _next_task_id,
        "title": task_data.title,
        "description": task_data.description,
        "status": "pending"

    }

    _tasks[_next_task_id] = task
    _next_task_id += 1

    return task



def get_all_tasks(status: str | None=None):

    if status is None:
        return list(_tasks.values())

    filtered_tasks = []

    for task in _tasks.values():
        if task["status"] == status:
            filtered_tasks.append(task)

    return filtered_tasks







def get_task_by_id(task_id: int):

    return _tasks.get(task_id)



def update_task(task_id: int, task_data: TaskUpdate):

    if task_id not in _tasks:
        return None

    update_data = task_data.model_dump(exclude_unset=True)

    _tasks[task_id].update(update_data)

    return _tasks[task_id]



def delete_task(task_id: int):

    if task_id not in _tasks:
        return False

    del _tasks[task_id]

    return True




