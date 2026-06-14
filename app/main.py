from fastapi import FastAPI

from .core.config import settings

# Import dos routers
from .routers.item import router as items_router

app = FastAPI(
    title=settings.PROJECT_NAME,
    description="API com FastAPI + SQLAlchemy",
    version="0.1.0",
)

# Inclui os routers
app.include_router(items_router, prefix="/items", tags=["items"])


@app.get("/")
async def root():
    return {"message": "Bem-vindo à FastAPI App!", "docs": "/docs", "status": "online"}


if __name__ == "__main__":
    import uvicorn

    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)
