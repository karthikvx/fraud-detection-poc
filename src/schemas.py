from pydantic import BaseModel

class Transaction(BaseModel):
    user_id: int
    amount: float
    merchant: str
    timestamp: str
    hour_of_day: int  # Extracted from timestamp for feature engineering
