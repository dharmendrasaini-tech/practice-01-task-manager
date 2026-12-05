# Task Manager API

## Overview

A REST API built using FastAPI for creating, retrieving, updating and deleting tasks.

The project uses a modular layered architecture with in-memory data storage.

## Features

- Create tasks with unique identifiers.
- Retrieve all tasks or a specific task.
- Partially update existing tasks.
- Delete tasks.
- Filter tasks by status.
- Request validation and error handling.
- Automated unit and integration testing.

## Technology Stack

- Python
- FastAPI
- Uvicorn
- Pydantic
- Pytest
- HTTPX

## Architecture

- **Router Layer** — Handles HTTP requests, responses and exceptions.
- **Schema Layer** — Defines data contracts and validation.
- **Repository Layer** — Handles CRUD operations, filtering and data storage.

## Installation

Create a virtual environment:

`python3 -m venv .venv`

Activate the virtual environment:

`source .venv/bin/activate`

Install dependencies:

`python -m pip install -r requirements.txt`

## Running the Application

Start the development server:

`uvicorn app.main:app --reload`

Access the interactive API documentation:

http://127.0.0.1:8000/docs

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/health` | Health check |
| POST | `/api/v1/tasks` | Create a task |
| GET | `/api/v1/tasks` | Retrieve all tasks |
| GET | `/api/v1/tasks/{task_id}` | Retrieve a specific task |
| PATCH | `/api/v1/tasks/{task_id}` | Partially update a task |
| DELETE | `/api/v1/tasks/{task_id}` | Delete a task |

Tasks can be filtered by status using the optional `status` query parameter.

Example:

`GET /api/v1/tasks?status=completed`

## Running Tests

Execute the complete test suite:

`python -m pytest -v`

### Test Summary

| Test Category | Passed |
|---|---:|
| Health endpoint | 1 |
| Schema unit tests | 19 |
| Repository unit tests | 6 |
| API integration tests | 8 |
| **Total** | **34** |

## Current Limitations

- Data is stored in memory and is lost when the application restarts.
- Storage is not shared across multiple application processes.
- Concurrent mutations are not handled safely.
- No database integration.
- No authentication or authorization.

## Project Status

MVP implementation and automated testing completed.