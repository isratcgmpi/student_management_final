from pydantic import BaseModel
from typing import Optional

class StudentCreate(BaseModel):
    name: str
    roll: str
    session: str
    email: str
    phone: str
    address: str
    department: str

class StudentResponse(StudentCreate):
    id: int

    class Config:
        from_attributes = True


class StudentUpdate(BaseModel):
    email: Optional[str] = None
    phone: Optional[str] = None
        