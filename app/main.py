from fastapi import FastAPI
from contextlib import asynccontextmanager
from app.models import Base
from app.routers import expenses
from app.database import engine





@asynccontextmanager
async def lifespan(app):
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield

app = FastAPI(lifespan=lifespan)

app.include_router(expenses.router)

@app.get("/health")
async def health():
    return {"status": "ok"}