# Task Manager API

## Overview

A REST API built using FastAPI for creating, retrieving, updating and deleting tasks.

The project uses a modular layered architecture with in-memory data storage.

## Technology Stack

- Python
- FastAPI
- Uvicorn
- Pydantic
- Pytest
- HTTPX

## Architecture

- Router Layer — Handles HTTP requests and responses.
- Schema — Defines data contracts and validation.
- Service Layer — Handles business logic.
- Repository Layer — Handles data access and storage.

## Installation

Create a virtual environment:

`python3 -m venv .venv`

Activate the virtual environment:

`source .venv/bin/activate`

Install dependencies:

`python -m pip install -r requirements.txt`

## Project Status

Under development.

