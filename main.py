from fastapi import FastAPI
from contextlib import asynccontextmanager
from config.database import engine, Base, get_db
from config.data_loader import DataLoader
from config.exception_handlers import add_exception_handlers
from controllers import movie_controller, director_controller, user_controller, auth_controller
import models


@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind=engine)

    from config.database import SessionLocal
    db = SessionLocal()
    try:
        data_loader = DataLoader(db)
        data_loader.load_test_data()
    finally:
        db.close()

    yield


app = FastAPI(
    title="Movie Rental System",
    description="Spring Boot-like movie rental API built with FastAPI",
    version="1.0.0",
    lifespan=lifespan
)

add_exception_handlers(app)

app.include_router(auth_controller.router)
app.include_router(movie_controller.router)
app.include_router(director_controller.router)
app.include_router(user_controller.router)


@app.get("/")
def read_root():
    return {"message": "Movie Rental System is running!"}


@app.get("/health")
def health_check():
    return {"status": "UP", "service": "movie-rental"}


if __name__ == "__main__":
    import uvicorn

    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)