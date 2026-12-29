from fastapi import FastAPI, HTTPException
from sqlalchemy import Select

from database import DB
from models import Member
from schema import SignUp, SignUpIn, SignUpOut
from pwdlib import PasswordHash

password_hash = PasswordHash.recommended()

#to have something to verify in case of a nonexistent username. preventing timing attacks
dummy_hash = password_hash.hash('password')

app = FastAPI()


def get_password_hash(password):
    return password_hash.hash(password)

@app.post('/members', response_model=SignUpOut)
def add_member(input: SignUpIn, db: DB):
    if input.password != input.confirm:
        raise HTTPException(status_code=400, detail="Passwords don't match")

    #check if email is unique
    existing_member = db.scalar(Select(Member).where(Member.email == input.email))
    print(existing_member)
    if existing_member:
        raise HTTPException(status_code=409, detail="Email already in use. Try logging in.")
    new_member = Member(name=input.name, password_hash=get_password_hash(input.password), email=input.email)
    db.add(new_member)
    db.commit()
    db.refresh(new_member)
    return new_member
    

#id, name, email (unique), password_hash, role (member or librarian), joined_at

