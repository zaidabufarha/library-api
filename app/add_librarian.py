import email
from getpass import getpass
import select

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.security import get_password_hash
from app.database import engine
from app.models import Member, Role

def main():
    with Session(engine) as db:
        librarian = db.scalar(select(Member).where(Member.role == Role.librarian))
        if librarian:
            print('This database already has a librarian, only they can add other librarians.')
            return
        name = input('Enter your name:\n')
        email = input('Enter your email:\n')
        password = getpass('Enter a password:\n')
        confirm = getpass('Confirm password:\n')
        if(password != confirm):
            print('Passwords don\'t match')
            return
        hash= get_password_hash(password=password)
        db.add(Member(email=email, name=name, password_hash=hash, role=Role.librarian))
        db.commit()
        return

if __name__ == '__main__':
    main()