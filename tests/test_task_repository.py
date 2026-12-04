import pytest

from app.repositories import tasks
from app.schemas.tasks import TaskCreate, TaskUpdate

@pytest.fixture(autouse=True)
def reset_repository():
    tasks._tasks.clear()
    tasks._next_task_id = 1


def test_create_task():

    #Arrange
    title = "FastAPI"
    description = "Learn FastAPI"

    task_data = TaskCreate(title=title, description=description)

    #Act

    task = tasks.create_task(task_data)

    #Assert

    assert task["id"] == 1
    assert task["title"] == title
    assert task["description"] == description
    assert task["status"] == "pending"

    assert tasks.get_task_by_id(task["id"]) == task



def test_unique_task_ids():

    #Arrange
    title1 = "Fastapi"
    title2 = "Python"
    description1 = "Learn fastapi"
    description2 = "Learn python"

    task_data_1 = TaskCreate(title=title1, description=description1)
    task_data_2 = TaskCreate(title=title2, description=description2)

    #Act
    task1 = tasks.create_task(task_data_1)
    task2 = tasks.create_task(task_data_2)

    #Assert
    assert task1["id"] != task2["id"]
    assert tasks.get_task_by_id(task1["id"]) == task1
    assert tasks.get_task_by_id(task2["id"]) == task2



def test_get_all_tasks():

    #Arrange
    task_data_1 = TaskCreate(title="learn python")
    task_data_2 = TaskCreate(title="learn fastapi")

    task1 = tasks.create_task(task_data_1)
    task2 = tasks.create_task(task_data_2)

    #Act
    result = tasks.get_all_tasks()

    #Assert
    assert len(result) == 2
    assert task1 in result
    assert task2 in result


def test_get_task_by_id():

    #Arrange
    task_data_1 = TaskCreate(title ="Study")
    task_data_2 = TaskCreate(title="Learn")

    task1 = tasks.create_task(task_data_1)
    task2 = tasks.create_task(task_data_2)

    #Assert

    result1 = tasks.get_task_by_id(task1["id"])
    result2 = tasks.get_task_by_id(task2["id"])


    assert task1 == result1
    assert task2 == result2


def test_update_task():

    #arrange
    title = "fastapi"
    description = "learn fastapi"

    task_data = TaskCreate(title=title, description=description)
    task = tasks.create_task(task_data)

    task_update_data = TaskUpdate(status="completed")
    task_update_id = task["id"]

    #act
    updated_task = tasks.update_task(task_id = task_update_id, task_data=task_update_data)

    assert updated_task is not None
    assert updated_task["id"] == task_update_id
    assert updated_task["title"] == title
    assert updated_task["description"] == description
    assert updated_task["status"] == "completed"

    assert tasks.get_task_by_id(task_update_id) == updated_task



def test_delete_task():

    #Arrange
    title = "sql"
    description = "learn sql"

    task_data = TaskCreate(title=title, description=description)

    task = tasks.create_task(task_data)
    task_id = task["id"]

    #Act

    result = tasks.delete_task(task_id)

    #assert

    assert tasks.get_task_by_id(task_id) is None
    assert result is True




    
    

