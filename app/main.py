from fastapi import FastAPI

app = FastAPI(title="Task Manager API")

#health endpoint
@app.get("/health")
def health_check():
    return {"status": "ok"}



