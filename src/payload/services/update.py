from payload.model import Payload, PayloadUpdate
from sqlalchemy.orm import  Session
from fastapi import HTTPException   

def update_payload(db:Session, payload_update:PayloadUpdate):
    payload = db.query(Payload).filter(Payload.id == payload_update.id).first()
    
    if not payload:
        raise HTTPException(status_code = 404, detail = f"payload not found: {payload_update.id}")
    
    if payload_update.data is not None:
        payload.data = payload_update.data
    if payload_update.prompt_id is not None:
        payload.prompt_id = payload_update.prompt_id

    db.commit()
    db.refresh(payload)

    return payload

