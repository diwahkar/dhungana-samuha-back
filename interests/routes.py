from typing import Annotated

from fastapi import Query

from index import app
from models import Interests, InterestPost
from sqlmodel import Session, select
from db_config import engine



@app.get('/interests', tags=['Interest'])
def get_interests(offset: int = 0, limit: Annotated[int, Query(le=100)] = 100):
    statement = select(Interests).offset(offset).limit(limit)
    with Session(engine) as session:
        interests = session.exec(statement).all()
    return [interest.model_dump() for interest in interests]


@app.get('/interests/{interest_id}', tags=['Interest'])
def get_interest(interest_id: int):
    statement = select(Interests).where(Interests.id==interest_id)
    with Session(engine) as session:
        interest = session.exec(statement).first()
        if interest is None:
            return 'interest not found'

        return interest.model_dump()


@app.post('/interests', tags=['Interest'])
def create_interest(requestBody: InterestPost):
    requestBody = requestBody.model_dump()
    interest = Interests()
    for key, value in requestBody.items():
        if key in interest.model_fields:
            setattr(interest, key, value)

    with Session(engine) as session:
        session.add(interest)
        session.commit()
        session.refresh(interest)
    return interest.id


@app.put('/interests/{interest_id}', tags=['Interest'])
def update_interest(interest_id: int, reqeustBody: InterestPost):
    statement = select(Interests).where(Interests.id==interest_id)
    with Session(engine) as session:
        interest = session.exec(statement).first()
        if interest is None:
            return 'interest not found'

        reqeustBody = reqeustBody.model_dump()
        for key, value in reqeustBody.items():
            if key in interest.model_fields:
                setattr(interest, key, value)

            session.add(interest)
            session.commit()
            session.refresh(interest)
        return interest.id


@app.delete('/interests/{interest_id}', tags=['Interest'])
def delete_interest(interest_id: int):
    statement = select(Interests).where(Interests.id==interest_id)
    with Session(engine) as session:
        interest = session.exec(statement).first()
        if interest is None:
            return 'interest not found'

        session.delete(interest)
        session.commit()
        return 'interest Deleted'


@app.get('/interests/member/{username}', tags=['Interest'])
def get_interests_by_member(username: str, offset: int = 0, limit: Annotated[int, Query(le=100)] = 100):
    statement = select(Interests).where(Interests.username==username).offset(offset).limit(limit)
    with Session(engine) as session:
        interests = session.exec(statement).all()
        return [ interest.model_dump() if interests else '' for interest in interests]
