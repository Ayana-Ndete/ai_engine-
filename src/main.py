from fastapi import FastAPI
from controller import router as execute_router


app = FastAPI()

app.include_router(execute_router)


@app.middleware("http")
async def log_request(request, call_next):
    print(f"Incoming request: {request.method} {request.url}")
    response = await call_next(request)
    print(f"Response status: {response.status_code}")
    return response1