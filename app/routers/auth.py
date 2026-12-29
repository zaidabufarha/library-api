
from fastapi import APIRouter, HTTPException
from sqlalchemy import select

from app.database import DB
from app.models import Member
from app.schema import LogIn, Token

from app.security import create_access_token, verify_password, dummy_hash

router = APIRouter(prefix='/auth', tags=['auth'])

@router.post('/login', response_model=Token, status_code=200)
def login(input: LogIn, db: DB):
    member = db.scalar(select(Member).where(Member.email==input.email))
    if not member:
        verify_password(input.password, dummy_hash)
        raise HTTPException(status_code=401, detail="Username and password don't match.")
    
    if not verify_password(input.password, member.password_hash):
        raise HTTPException(status_code=401, detail="Username and password don't match.")
    return Token(access_token=create_access_token(member.id))