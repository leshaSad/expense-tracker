import asyncio
from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.routers import expenses
from bot.main import bot, dp  # <-- Импортируем бота


@asynccontextmanager
async def lifespan(app: FastAPI):
    asyncio.create_task(dp.start_polling(bot))
    yield

app = FastAPI(lifespan=lifespan)
app.include_router(expenses.router)

@app.get("/health")
async def health():
    return {"status": "ok"}