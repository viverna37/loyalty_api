import json
from typing import Any, AsyncGenerator

from fastapi import Depends, Header, HTTPException, Request

from api.services.user_service import UserService
from database.db import db
from api.utils.telegram_auth import verify_init_data
from api.services.loyalty_service import LoyaltyService
from database.models import SpendIntents
from database.repository.loyalty_repository import LoyaltyRepository
from database.repository.bonuslots_repository import BonusLotsRepository
from database.repository.operations_repository import OperationsRepository
from database.repository.spend_intest_repository import SpendIntentRepository
from database.repository.user_repository import UserRepository


# ---------- DB ----------
async def get_session() -> AsyncGenerator[Any, Any]:
    async with db.session() as session:
        yield session


# ---------- AUTH ----------
def verify_service_code(request: Request):
    config = request.app.state.config
    if request.headers.get("X-SERVICE-KEY") != config.api.service_code:
        raise HTTPException(status_code=403, detail="Forbidden")



async def get_current_user(
    request: Request,
    x_telegram_init_data: str = Header(..., alias="X-Telegram-Init-Data"),
) -> dict:
    """
    Валидирует Telegram WebApp initData и возвращает user-контекст.
    """
    print(x_telegram_init_data)
    config = request.app.state.config

    try:
        data = verify_init_data(
            init_data=x_telegram_init_data,
            bot_token=config.tg_bot.token,
        )
    except Exception:
        raise HTTPException(status_code=401, detail="Invalid initData")

    user_raw = data.user
    if not user_raw:
        raise HTTPException(status_code=401, detail="No user in initData")

    return {
        "telegram_id": int(user_raw.id),
        "is_admin": int(user_raw.id) in config.tg_bot.admin_ids,
    }


async def get_current_admin(
    user: dict = Depends(get_current_user),
) -> dict:
    if not user["is_admin"]:
        raise HTTPException(status_code=403, detail="Admin only")

    return user

def get_loyalty_service(
    session = Depends(get_session),
) -> LoyaltyService:
    return LoyaltyService(
        loyalty_repo=LoyaltyRepository(session),
        bonus_lots_repo=BonusLotsRepository(session),
        operations_repo=OperationsRepository(session),
        spend_intent_repo=SpendIntentRepository(session)
    )

def get_user_service(
    session = Depends(get_session),
) -> UserService:
    return UserService(
        loyalty_repo=LoyaltyRepository(session),
        user_repo=UserRepository(session)
    )