from datetime import datetime
from sqlalchemy import CheckConstraint, DateTime, func, ForeignKey, true
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, MappedAsDataclass
from enum import StrEnum



class Role(StrEnum):
    member = 'member'
    librarian= 'librarian'

class Base(DeclarativeBase, MappedAsDataclass, kw_only=True):
    pass

class Book(Base):
    __tablename__ = 'books'

    id: Mapped[int] = mapped_column(primary_key=True, init=False)
    title: Mapped[str]
    author: Mapped[str]
    isbn: Mapped[str] = mapped_column(unique=True)
    total_copies: Mapped[int] = mapped_column(CheckConstraint('total_copies >= 0', name='zero or more'))

class Member(Base):
    __tablename__ = 'members'

    id: Mapped[int] = mapped_column(primary_key=True, init=False)
    name: Mapped[str]
    email: Mapped[str] = mapped_column(unique=True)
    password_hash: Mapped[str]
    role: Mapped[Role] = mapped_column(default=Role.member)
    joined_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), init=False)

class Loan(Base):
    __tablename__ = 'loans'

    id: Mapped[int] = mapped_column(primary_key=True, init=False)
    book_id: Mapped[int] = mapped_column(ForeignKey('books.id'), index=True)
    member_id: Mapped[int] = mapped_column(ForeignKey('members.id'), index=True)
    borrowed_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), init=False)
    due_at: Mapped[datetime] = mapped_column(DateTime(timezone=True))
    returned_at: Mapped[datetime|None] = mapped_column(DateTime(timezone=True), init=False)

 #id, book_id (foreign key), member_id (foreign key), borrowed_at, due_at, returned_at (nullable)