from datetime import datetime
from typing import Optional

from pydantic import BaseModel, ConfigDict


class TelegramAuthRequest(BaseModel):
    telegram_id: int
    username: str | None
    full_name: str


class UserSchema(BaseModel):
    id: int
    telegram_id: int
    full_name: str
    username: str | None
    created_at: Optional[datetime]

    model_config = ConfigDict(from_attributes=True)


class LoyaltySchema(BaseModel):
    id: int
    telegram_id: int
    balance: int

    model_config = ConfigDict(from_attributes=True)

class TelegramAuthResponse(BaseModel):
    user: UserSchema
    loyalty: LoyaltySchema