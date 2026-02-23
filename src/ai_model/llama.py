from ollama import Ollama
from ..models.payload import Payload
from ..models.prompt import Prompt

def run_llama(prompt:Prompt, payload:Payload):
    ollama = Ollama()
    response = ollama.generate(prompt.prompt, payload.data)
    return response