import pytest
from pydantic import ValidationError

from app.schemas.tasks import TaskCreate, TaskResponse, TaskUpdate

#TaskCreate tests

def test_task_create_valid_data():

    #Arrange
    title = "Learn FastAPI"
    description = "Practice REST API development"

    #Act
    task = TaskCreate(title=title, description=description)

    #Assert 
    assert task.title == title
    assert task.description == description


def test_task_create_optional_description():
    #Arrange
    title = "Learn Python"
 

    #Act
    task_omitted = TaskCreate(title=title)
    task_null = TaskCreate(title=title, description=None)

    #Assert
    assert task_omitted.title == title
    assert task_omitted.description is None
    

    assert task_null.title == title
    assert task_null.description is None


def test_task_create_missing_title():

    #Arrange
    description = "Practice Python"

    #Act and assert
    with pytest.raises(ValidationError):
        TaskCreate.model_validate({"description": description})


def test_task_create_strips_title_whitespace():

    #Arrange
    title = "   Learn something  "
    description = "Do learn something"

    expected_title = "Learn something"

    #Act
    task = TaskCreate(title=title, description=description)

    #Assert
    assert task.title == expected_title

@pytest.mark.parametrize("title", ["", "   ", None, 123])
def test_task_create_invalid_title(title):

    with pytest.raises(ValidationError):
        TaskCreate.model_validate({"title": title})



#TaskUpdate tests
def test_task_update_valid_data():

    #Arrange
    title = "Fastapi"
    description = "Learn fastapi"
    status = "completed"


    #Act
    task = TaskUpdate(title=title, description=description, status=status)

    #Assert
    assert task.title == title
    assert task.description == description
    assert task.status == status


def test_task_update_partial_data():

    #Arrange
    status = "pending"

    #Act
    task = TaskUpdate(status=status)

    #Assert 
    assert task.status == status
    assert task.title is None
    assert task.description is None

    assert task.model_dump(exclude_unset=True) == {"status": "pending"}




def test_task_update_empty_data():

    #Arrange

    #Act
    task = TaskUpdate()

    #Assert
    assert task.model_dump(exclude_unset=True) == {}


@pytest.mark.parametrize("title", ["", "   ", None, 123])
def test_task_update_invalid_title(title):


    with pytest.raises(ValidationError):
        TaskUpdate.model_validate({"title": title})

@pytest.mark.parametrize("status", ["invalid", None])
def test_task_update_invalid_status(status):

    with pytest.raises(ValidationError):
        TaskUpdate.model_validate({"status": status})



def test_task_update_clear_description():


    task = TaskUpdate(description=None)

    assert task.model_dump(exclude_unset=True) == {"description": None}


def test_task_response_valid_data():

    id = 12
    title = "learn sql"
    description = "learn databases"
    status = "completed"

    task = TaskResponse(id=id, title=title, description=description, status=status)

    assert task.id == id
    assert task.title == title
    assert task.description == description
    assert task.status == status

    



