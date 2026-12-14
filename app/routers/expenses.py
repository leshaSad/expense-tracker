from datetime import UTC, datetime

from fastapi import APIRouter, Depends
from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_session
from app.models import Expense
from app.schemas import ExpenseCreate, ExpenseRead

router = APIRouter(prefix="/expenses", tags=["expenses"])

@router.post("", response_model=ExpenseRead, status_code=201)
async def create_expense(
    payload: ExpenseCreate,
    session: AsyncSession = Depends(get_session)
        ):
    expense = Expense(**payload.model_dump())
    session.add(expense)
    await session.commit()
    await session.refresh(expense)

    return expense

@router.get("/today")
async def get_today_total(
    user_id: int,
    session: AsyncSession = Depends(get_session)
    ):
    today_start = datetime.now(UTC).replace(hour=0, minute=0, second=0, microsecond=0)

    total = await session.scalar(
    select(func.coalesce(func.sum(Expense.amount), 0))
    .where(Expense.user_id == user_id)
    .where(Expense.created_at >= today_start)
)

    return {"user_id": user_id, "total": float(total)}



