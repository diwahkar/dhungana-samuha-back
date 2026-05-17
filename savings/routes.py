from typing import Annotated

from fastapi import Query

from index import app
from models import Savings, SavingPost
from sqlmodel import Session, select
from db_config import engine



@app.get('/savings', tags=['Saving'])
def get_savings(offset: int = 0, limit: Annotated[int, Query(le=100)] = 100):
    statement = select(Savings).offset(offset).limit(limit)
    with Session(engine) as session:
        savings = session.exec(statement).all()
    return [saving.model_dump() for saving in savings]


@app.get('/savings/{saving_id}', tags=['Saving'])
def get_saving(saving_id: int):
    statement = select(Savings).where(Savings.id==saving_id)
    with Session(engine) as session:
        saving = session.exec(statement).first()
        if saving is None:
            return 'saving not found'

        return saving.model_dump()


@app.post('/savings', tags=['Saving'])
def create_saving(requestBody: SavingPost):
    requestBody = requestBody.model_dump()
    saving = Savings()
    for key, value in requestBody.items():
        if key in saving.model_fields:
            setattr(saving, key, value)

    with Session(engine) as session:
        session.add(saving)
        session.commit()
        session.refresh(saving)
    return saving.id


@app.put('/savings/{saving_id}', tags=['Saving'])
def update_saving(saving_id: int, reqeustBody: SavingPost):
    statement = select(Savings).where(Savings.id==saving_id)
    with Session(engine) as session:
        saving = session.exec(statement).first()
        if saving is None:
            return 'saving not found'

        reqeustBody = reqeustBody.model_dump()
        for key, value in reqeustBody.items():
            if key in saving.model_fields:
                setattr(saving, key, value)

            session.add(saving)
            session.commit()
            session.refresh(saving)
        return saving.id


@app.delete('/savings/{saving_id}', tags=['Saving'])
def delete_saving(saving_id: int):
    statement = select(Savings).where(Savings.id==saving_id)
    with Session(engine) as session:
        saving = session.exec(statement).first()
        if saving is None:
            return 'saving not found'

        session.delete(saving)
        session.commit()
        return 'saving Deleted'


@app.get('/savings/member/{username}', tags=['Saving'])
def get_savings_by_member(username: str, offset: int = 0, limit: Annotated[int, Query(le=100)] = 100):
    statement = select(Savings).where(Savings.username==username).offset(offset).limit(limit)
    with Session(engine) as session:
        savings = session.exec(statement).all()
        return [ saving.model_dump() if savings else '' for saving in savings]
