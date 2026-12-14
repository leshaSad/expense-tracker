from datetime import datetime

from pydantic import BaseModel, Field


class ExpenseCreate(BaseModel):
    user_id: int
    description: str = Field(min_length=1, max_length=255)
    amount: float = Field(gt=0)

class ExpenseRead(BaseModel):
    id: int
    user_id: int
    description: str
    amount: float
    created_at: datetime
    model_config = {"from_attributes": True}
