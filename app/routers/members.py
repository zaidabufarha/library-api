
from fastapi import APIRouter, HTTPException
from sqlalchemy import select

from app.database import DB
from app.models import Member
from app.schema import SignUpIn, SignUpOut

from app.security import get_password_hash

router = APIRouter(prefix='/members', tags=['members'])

@router.post('', response_model=SignUpOut, status_code=201)
def add_member(input: SignUpIn, db: DB):
    if input.password != input.confirm:
        raise HTTPException(status_code=400, detail="Passwords don't match")

    #check if email is unique
    existing_member = db.scalar(select(Member).where(Member.email == input.email))
    print(existing_member)
    if existing_member:
        raise HTTPException(status_code=409, detail="Email already in use. Try logging in.")
    new_member = Member(name=input.name, password_hash=get_password_hash(input.password), email=input.email)
    db.add(new_member)
    db.commit()
    db.refresh(new_member)
    return new_member