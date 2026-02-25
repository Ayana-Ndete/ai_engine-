from typer import prompt

from ..models.prompt import Prompt, PromptCreate
from fastapi import HTTPException
from sqlalchemy.orm import Session
from ..models.payload import Payload, PayloadCreate, PayloadUpdate
from ..ai_model.llama import run_llama
from ..constants import ProcessStatus

from .create import create_payload
from .update import update_payload
from ..models.response import Response

import requests



# submiting  payload to a prompt
def prompt_submit(db:Session, payload:Payload):
    prompt = db.query(Prompt).filter(Prompt.id == payload.prompt_id).first()
    if not prompt:
        raise HTTPException(status_code=404, detail="Prompt not found")
    saved_payload = create_payload(db, PayloadCreate(
        name = f"payload for prompt {prompt.id}",
        description = f"payload for prompt {prompt.id}",
        project_id = prompt.project_id,
        data = payload.data,
        status=ProcessStatus.processing,
        callback_url=payload.callback_url
    ))

    response = run_llama(prompt, saved_payload)
    if not response:
        raise HTTPException(status_code=500, detail="AI processing failed")
    send_callback(db,saved_payload,response)
    return saved_payload

def send_callback(db:Session, payload:Payload, response:Response):
    url = payload.callback_url
    if url:
        try:
            requests.post(url, json={
                "prompt_id": payload.prompt_id,
                "response": response.data
            })
            update_payload(db, PayloadUpdate(
                id=payload.id,
                status=ProcessStatus.completed
            ))
        except Exception as e:
            print(f"Failed to send callback: {e}")
            update_payload(db, PayloadUpdate(
                id=payload.id,
                status=ProcessStatus.callback_failed
            ))
        pass
    else:
        print("No callback URL provided, skipping callback")


 