from database import SessionLocal
from model.students import Student

class StudentRepository:
    def __init__(self):
        self.connection = SessionLocal()

    def add_student(self, student: Student):
        self.connection.add(student)
        model = self.connection.refresh(student)
        self.connection.commit()
        return model 