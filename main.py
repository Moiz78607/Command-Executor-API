from fastapi import FastAPI
from routes.system import router as system_router

app = FastAPI(
    title="Linux Command Executor API",
    version="1.0.0",
    description="API for executing predefined Linux system commands."
)


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }


app.include_router(
    system_router,
    prefix="/system",
    tags=["System Commands"]
)