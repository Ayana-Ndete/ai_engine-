from prompt.model import Prompt, PromptUpdate
from database.config import Session
from fastapi import HTTPException
def prompt_update(db:Session, prompt_update:PromptUpdate):
    prompt = db.query(Prompt).filter(Prompt.id == prompt_update.id).first()

    if prompt.name is not None:
        prompt.name = prompt_update.name
    if prompt.description is not None:
        prompt.description = prompt_update.description
    if prompt.project_id is not None:
        prompt.project_id = prompt_update.project_id
    if prompt.data is not None:
        prompt.data = prompt_update.data

    db.commit()
    db.refresh(prompt)

    return prompt




