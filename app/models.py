import datetime
from sqlalchemy import BigInteger, DateTime, Numeric, String, func
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


class Base(DeclarativeBase):
    pass

class Expense(Base):
    __tablename__ = "expenses"
    id: int = mapped_column(BigInteger, primary_key=True)
    user_id: int = mapped_column(BigInteger, index=True)
    description: str = mapped_column(String(255))
    amout: float = mapped_column(Numeric(10, 2))
    created_at: datetime = mapped_column(DateTime(timezone=True), server_default=func.now())
