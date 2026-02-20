from prompt.model import Prompt, PromptDelete
from database.config import Session
from fastapi import HTTPException

def delete_prompt(db:Session, prompt_delete:PromptDelete):
    prompt = db.query(Prompt).filter(Prompt.id == prompt_delete.id).first()
    if prompt:
        db.delete(prompt)
        db.commit() 
        return{
            "message": f"the prompt with id {prompt_delete.id} has been deleted successfully"
        }
    raise HTTPException(status_code = 404, detail = f"prompt not found: {prompt_delete.id}")