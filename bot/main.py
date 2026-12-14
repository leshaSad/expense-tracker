import asyncio
import logging

import httpx
from aiogram import Bot, Dispatcher, F
from aiogram.filters import Command
from aiogram.types import Message

from app.config import settings

logging.basicConfig(level=logging.INFO)
bot = Bot(token=settings.bot_token)
dp = Dispatcher()

@dp.message(Command("start"))
async def start(message: Message):
    await message.answer("Привет! Пиши траты в формате: <описание> <сумма>\nНапример: кофе 300")


@dp.message(Command("today"))
async def today(message: Message):
    async with httpx.AsyncClient(base_url=settings.api_url) as client:
        r = await client.get("/expenses/today", params={"user_id": message.from_user.id})
        r.status_code
    total = r.json()["total"]
    await message.answer(f"За сегодня потрачено: {total} руб.")

@dp.message(F.text)
async def handel_expense(message: Message):
    text = message.text
    parts = text.rsplit(maxsplit=1)
    if len(parts) != 2:
        await message.answer("Формат: описание сумма")
        return
    try:
        amount = float(parts[1])
    except httpx.RequestError:
        await message.answer("Сумма должна быть числом")
        return
    async with httpx.AsyncClient(base_url=settings.api_url) as client:
                r = await client.post("/expenses", json={
            "user_id": message.from_user.id,
            "description": parts[0],
            "amount": amount
        })
                await client.post("/expenses", json={"user_id": message.from_user.id, "description": parts[0], "amount": amount})
                if r.status_code == 201:
                    await message.answer(f"Записал: {parts[0]} — {amount} руб.")



async def main():
    print("=== БОТ ЗАПУСКАЕТСЯ ===")  # <-- Добавь это
    await dp.start_polling(bot)

if __name__ == "__main__":
    print("=== СКРИПТ СТАРТОВАЛ ===") # <-- И это
    asyncio.run(main())