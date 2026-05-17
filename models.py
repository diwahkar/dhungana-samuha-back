from datetime import datetime

from sqlmodel import Field, SQLModel


class Members(SQLModel, table=True):

    id       : int | None = Field(primary_key=True) # int | None means we may or may not pass the int value to id duing Member object creation
    name     : str = Field(index=True)
    username : str = Field(index=True, unique=True)
    contact  : str
    isActive : bool | None = Field(default=True)


class MemberPost(SQLModel):

    name     : str
    username : str
    contact  : str


class Savings(SQLModel, table=True):

    id               : int | None = Field(primary_key=True) # int | None means we may or may not pass the int value to id duing Member object creation
    amount           : int = Field(default=1000)
    date             : datetime = Field(default=None)
    username         : str | None = Field(foreign_key='members.name')
    isActive         : bool | None = Field(default=True)



class SavingPost(SQLModel):

    amount           : int = Field(default=1000)
    date             : datetime = Field(default=None)
    username         : str | None
    isActive         : bool | None = Field(default=True)



class Loans(SQLModel, table=True):

    id             : int | None = Field(primary_key=True) # int | None means we may or may not pass the int value to id duing Member object creation
    amount         : int
    date_taken     : datetime = Field(default_factory=datetime.now())
    date_returned  : datetime = Field(default=None)
    username       : str = Field(foreign_key='members.name')
    isActive       : bool | None = Field(default=True)


class LoanPost(SQLModel):

    amount         : int | None
    date_taken     : datetime = Field(default_factory=datetime.now())
    date_returned  : datetime = Field(default=None)
    username       : str
    isActive       : bool | None = Field(default=True)



class Interests(SQLModel, table=True):

    id               : int | None = Field(primary_key=True) # int | None means we may or may not pass the int value to id duing Member object creation
    amount           : int = Field(default=1000)
    date             : datetime = Field(default=None)
    username         : str | None = Field(foreign_key='members.name')
    loan_id          : int | None = Field(default=None, foreign_key='loans.id')
    isActive         : bool | None = Field(default=True)



class InterestPost(SQLModel):

    amount           : int = Field(default=1000)
    loan_interest    : int | None = Field(default=None)
    date             : datetime = Field(default=None)
    username         : str | None
    loan_id          : int | None
    isActive         : bool | None = Field(default=True)
