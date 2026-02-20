from payload.model import Payload, PayloadDelete, PayloadOutput
from database.config import Session
from fastapi import HTTPException

def delete_payload(db:Session, payload_delete:PayloadDelete) :
    payload = db.query(Payload).filter(Payload.id == payload_delete.id).first()
    if payload:
        db.delete(payload)
        db.commit() 
        return{
            "message": f"the payload with id {payload_delete.id} has been deleted successfully"
        }
    raise HTTPException(status_code = 404, detail = f"payload not found: {payload_delete.id}")

     


    

