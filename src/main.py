from fastapi import FastAPI
from .routers import default
app = FastAPI()

app.include_router(default.router, prefix="/api", tags=["api"])


@app.middleware("http")
async def log_request(request, call_next):
    print(f"Incoming request: {request.method} {request.url}")
    response = await call_next(request)
    print(f"Response status: {response.status_code}")
    return response


@app.get("/health")
async def root():
    return {"status": "Running"}