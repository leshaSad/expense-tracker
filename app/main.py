import asyncio
from contextlib import asynccontextmanager
from fastapi import FastAPI
from app.database import engine
from app.models import Base
from app.routers import expenses
from bot.main import dp, bot  # <-- Импортируем бота

@asynccontextmanager
async def lifespan(app: FastAPI):
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    
    # Запускаем бота в фоне
    asyncio.create_task(dp.start_polling(bot))
    
    yield

app = FastAPI(lifespan=lifespan)
app.include_router(expenses.router)

@app.get("/health")
async def health():
    return {"status": "ok"}