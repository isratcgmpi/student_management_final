from sqlalchemy import Column, Integer, String
from database import Base

class Student(Base):
    __tablename__ = "Students"
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(50))
    roll = Column(String(50), unique=True, nullable=False)
    session = Column(String(50))
    email = Column(String(50))
    phone = Column(String(50))
    address = Column(String(50))
    department = Column(String(50))