from fastapi  import Depends 
from sqlalchemy import Column, Integer, String, JSON
from sqlalchemy.orm import Session
from database.config import Base
from database.config import Session
from prompt.model import Prompt, PromptCreate, PromptOutput

def create_prompt(db:Session, prompt:PromptCreate):
    prompt_data = Prompt(
        name = prompt.name,
        description = prompt.description,
        project_id = prompt.project_id,
        data = prompt.data
        
    )
    db.add(prompt_data)
    db.commit()
    db.refresh(prompt_data)

    return prompt_data



    

