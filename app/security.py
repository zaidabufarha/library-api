from datetime import datetime, timedelta, timezone
import os
from typing import Annotated

from fastapi import Depends, HTTPException
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
import jwt
from pwdlib import PasswordHash

from app.database import DB
from app.models import Member


password_hash = PasswordHash.recommended()

#to have something to verify in case of a nonexistent username. preventing timing attacks
dummy_hash = password_hash.hash('password')

SECRET_KEY = os.environ['SECRET_KEY']
ALGORITHM = 'HS256'
ACCESS_TOKEN_EXPIRE_MINUTES = 30

bearer = HTTPBearer()



def get_password_hash(password):
    return password_hash.hash(password)

def verify_password(password, hashed_password):
    return password_hash.verify(password,hashed_password)

def create_access_token(id:int):
    data={'sub':str(id), 'exp': datetime.now(timezone.utc) + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)}
    return jwt.encode(data,SECRET_KEY,algorithm=ALGORITHM)

def get_current_user(token: Annotated[HTTPAuthorizationCredentials, Depends(bearer)], db:DB):
    invalid_token= HTTPException(status_code=401,detail='Invalid token', headers={'WWW-Authenticate':'Bearer'})
    try:
        payload = jwt.decode(token.credentials, SECRET_KEY, algorithms=[ALGORITHM])
        id = payload.get('sub')
        if not id:
            raise invalid_token
    except jwt.InvalidTokenError:
        raise invalid_token
    user = db.get(Member,int(id))
    if not user:
        raise invalid_token
    return user

CurrentUser = Annotated[Member, Depends(get_current_user)]
