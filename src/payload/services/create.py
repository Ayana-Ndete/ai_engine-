from fastapi import Depends
from sqlalchemy.orm import Session
from sqlalchemy import Column, Integer, String, JSON
from database.config import Base
from payload.model import Payload, PayloadCreate, PayloadOutput

def create_payload(db:Session , payload:PayloadCreate):
    payload_data = Payload(
        data = payload.data,
        prompt_id = payload.prompt_id
    )
    db.add(payload_data)
    db.commit()
    db.refresh(payload_data)

    return payload_data




