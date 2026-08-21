from fastapi import FastAPI

from app.routes import laptop


app = FastAPI()


app.include_router(laptop.router)


@app.get("/")
def home():
    return {
        "message": "FastAPI is running"
    }