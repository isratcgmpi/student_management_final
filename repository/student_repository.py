from database import SessionLocal
from model.student import Student

class StudentRepository:
    def __init__(self):
        self.connection = SessionLocal()

    def get_students(self):
        return self.connection.query(Student).all()
    
    def add_student(self, student: Student):
        self.connection.add(student)
        self.connection.flush()
        self.connection.refresh(student)
        self.connection.commit()
        return student

    def update_student(self, roll:str, data:dict):
        student = self.connection.query(Student).filter(Student.roll == roll).first()
        if student is None:
            return

        for key, value in data.items():
            setattr(student, key, value)
        self.connection.commit()
        self.connection.refresh(student)
        return student