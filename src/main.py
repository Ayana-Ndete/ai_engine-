from fastapi import FastAPI
from controller import router as execute_router


app = FastAPI()

app.include_router(execute_router)


