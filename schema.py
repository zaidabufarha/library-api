from datetime import datetime

from pydantic import BaseModel

from models import Role

class SignUp(BaseModel):
    name: str
    email: str

class SignUpIn(SignUp):
    password: str
    confirm: str

class SignUpOut(SignUp):
    id: int
    role: Role
    joined_at: datetime