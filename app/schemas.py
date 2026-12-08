from pydantic import BaseModel, Field
from datetime import datetime

class ExpenseCreate(BaseModel):
    user_id: int
    description: str = Field(min_length=1, max_length=255)
    amount: float = Field(gt=0)

class ExpenseRead(BaseModel):
    id: int
    user_id: int
    description: str
    amoutn: float
    created_at: datetime
    model_config = {"from_attributes": True}
