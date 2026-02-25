from pyexpat.errors import messages

from httpx import AsyncClient
import ollama   
from sqlalchemy.orm import Session
from ..models.payload import Payload
from ..models.prompt import Prompt
from ..models.response import ResponseCreate
from ..constants import ProcessStatus

from src.services.update import update_payload
from src.services.create import create_response
from src.models.payload import PayloadUpdate

async def run_llama(prompt:Prompt, payload:Payload , db:Session ):
    print(f"Sending prompt to LLaMA: {prompt} with payload: {payload}")
    messages = [
        {'role':'user', 'content': prompt},
        {'role':'user', 'content': payload.data}
    ]
    update_payload(db, PayloadUpdate(
        id=payload.id,
        status=ProcessStatus.processing
    ))
    try:
        async with AsyncClient() as client:
            response = await client.chat(model = "llama2", messages = messages)
        create_response(db, ResponseCreate(
            data = response,
            prompt_id = prompt.id,
            payload_id = payload.id
        ))
        return create_response
    except Exception as e:
        update_payload(db, PayloadUpdate(
            id=payload.id,
            status=ProcessStatus.ai_failed
        ))
        return None
         

    





