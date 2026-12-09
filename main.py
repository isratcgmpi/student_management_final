from fastapi import FastAPI
from model.student import Student
from database import Base, engine
from routers.student_controller import router

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Student Management")
app.include_router(router)