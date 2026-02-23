from ..models.prompt import Prompt, PromptCreate
from fastapi import HTTPException
from sqlalchemy.orm import Session
from ..models.payload import Payload
from ai_model.llama import run_llama


# submiting 
def prompt_submit(db:Session, payload:Payload):
    prompt = db.query(Prompt).filter(Prompt.id == payload.prompt_id).first()
    if not prompt:
        raise HTTPException(status_code=404, detail="Prompt not found")
    # here we can add the logic to submit the prompt to the LLM and get the response
    # for now we will just return the prompt as the response
    
    return {"response": run_llama(prompt,payload)}