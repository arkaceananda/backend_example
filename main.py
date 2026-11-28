from fastapi import FastAPI

app = FastAPI(
    title="My FastAPI App",
    description="My FastAPI App",
    version="0.1.0",
    docs_url="/docs",
    redoc_url="/redoc",
    openapi_url="/openapi.json",
)

@app.get("/")
async def root():
    return {"message": "Hello FastAPI!"}