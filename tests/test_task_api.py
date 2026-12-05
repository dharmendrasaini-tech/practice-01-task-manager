import pytest
from fastapi.testclient import TestClient

from app.main import app
from app.repositories import tasks

client = TestClient(app)

@pytest.fixture(autouse=True)
def reset_repository():
    tasks._tasks.clear()
    tasks._next_task_id = 1


def test_create_task():

    #Arrange
    payload = {
        "title": "Learn Python",
        "description": "Practice functions"
    }

    expected = {
        "id": 1,
        "title": "Learn Python",
        "description": "Practice functions",
        "status": "pending"
    }

    #Act
    response = client.post("/api/v1/tasks", json=payload)

    #Assert
    assert response.status_code == 201
    assert response.json() == expected


def test_get_all_tasks():

    #Arrange
    payload_1 = {
        "title": "Learn python",
        "description": "By making projects"
    }

    payload_2 = {
        "title": "Learn sql",
        "description": "By making sql projects"
    }

    expected_1 = {
        "id": 1,
        "title": "Learn python",
        "description": "By making projects",
        "status": "pending"
    }

    expected_2 = {
            "id": 2,
            "title": "Learn sql",
            "description": "By making sql projects",
            "status": "pending"
        }

    expected_list = [expected_1, expected_2]

    create_resource_1 = client.post("/api/v1/tasks", json=payload_1)
    create_resource_2 = client.post("/api/v1/tasks", json=payload_2)

    assert create_resource_1.status_code == 201
    #Act
    response = client.get("/api/v1/tasks")

    #assert

    assert response.status_code == 200
    assert response.json() == expected_list

    
def test_get_task_by_id():

    #Arrange
    payload = {
        "title": "python",
        "description": "learn python"
    }

    expected = {
        "id": 1,
        "title": "python",
        "description": "learn python",
        "status": "pending"
    }

    create_resource = client.post("/api/v1/tasks", json=payload)

    assert create_resource.status_code == 201

    task_id = create_resource.json()["id"]

    #Act



    get_task = client.get(f"/api/v1/tasks/{task_id}")


    #Assert 

    assert get_task.status_code == 200

    assert get_task.json() == expected


def test_update_task():

    #Arrange
    payload = {
        "title": "python",
        "description": "learn python"
    }

    update_payload = {"description": "learn python by making projects"}

    expected = {
        "id":1,
        "title": "python",
        "description": "learn python by making projects",
        "status": "pending"
    }

    task = client.post("/api/v1/tasks", json=payload)

    assert task.status_code == 201

    task_id = task.json()["id"]


    #Act

    update_task = client.patch(f"/api/v1/tasks/{task_id}", json=update_payload)

    #Assert

    assert update_task.status_code == 200

    assert update_task.json() == expected




def test_delete_task():

    #Arrange

    payload = {
        "title": "python",
        "description": "learn python"
    }

    task = client.post("/api/v1/tasks", json=payload)

    assert task.status_code == 201

    task_id = task.json()["id"]

    #Act

    deleted_task = client.delete(f"/api/v1/tasks/{task_id}")

    
    #Assert
    assert deleted_task.status_code == 204

    assert deleted_task.content == b""

    get_response = client.get(f"/api/v1/tasks/{task_id}")

    assert get_response.status_code == 404


def test_filter_tasks_by_status():

    #Arrange

    payload_1 = {
        "title": "python",
        "description": "learn python"
    }

    payload_2 = {
        "title": "fastapi",
        "description": "learn fastapi"
    }

    expected_1 = {
        "id": 1,
        "title": "python",
        "description": "learn python",
        "status": "completed"
    }


    expected_2 = {
        "id": 2,
        "title": "fastapi",
        "description": "learn fastapi",
        "status": "pending"
    }

    task1 = client.post("/api/v1/tasks", json=payload_1)
    task2 = client.post("/api/v1/tasks", json=payload_2)

    assert task1.status_code == 201
    assert task2.status_code == 201

    task1_id = task1.json()["id"]

    update_payload = {"status": "completed"}

    task1_update = client.patch(f"/api/v1/tasks/{task1_id}",json=update_payload)

    assert task1_update.status_code == 200


    #Act

    completed_resource = client.get("/api/v1/tasks?status=completed")
    pending_resource = client.get("/api/v1/tasks?status=pending")

    #Assert

    assert completed_resource.status_code == 200
    assert pending_resource.status_code == 200
    assert completed_resource.json() == [expected_1]
    assert pending_resource.json() == [expected_2]



def test_nonexistent_task():

    task_id = 999
    expected = {"detail": "Task not found"}


    #Act
    get_response = client.get(f"/api/v1/tasks/{task_id}")

    patch_response = client.patch(f"/api/v1/tasks/{task_id}", json={"status": "completed"})

    delete_response = client.delete(f"/api/v1/tasks/{task_id}")

    assert get_response.status_code == 404
    assert get_response.json() == expected

    assert patch_response.status_code == 404
    assert patch_response.json() == expected

    assert delete_response.status_code == 404
    assert delete_response.json() == expected




def test_invalid_request():

    #Arrange
    payload = {
        "title": "",
        "description": "Learn Python"
    }

    #act
    response = client.post("/api/v1/tasks", json=payload)

    #Assert
    assert response.status_code == 422

    get_response = client.get("/api/v1/tasks")

    assert get_response.status_code == 200
    assert get_response.json() == []

    




    

