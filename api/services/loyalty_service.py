import secrets
from typing import Optional, Sequence
from datetime import datetime, timedelta

from sqlalchemy.util import await_fallback

from api.models.loyalty import HistoryItem, SpendIntentResponse
from database.repository.loyalty_repository import LoyaltyRepository
from database.repository.bonuslots_repository import BonusLotsRepository
from database.repository.operations_repository import OperationsRepository
from database.repository.spend_intest_repository import SpendIntentRepository


class LoyaltyService:
    def __init__(
        self,
        loyalty_repo: LoyaltyRepository,
        bonus_lots_repo: BonusLotsRepository,
        operations_repo: OperationsRepository,
        spend_intent_repo: SpendIntentRepository
    ):
        self.loyalty_repo = loyalty_repo
        self.bonus_lots_repo = bonus_lots_repo
        self.operations_repo = operations_repo
        self.spend_intent_repo = spend_intent_repo


    async def get_balance(self, telegram_id: int) -> int:
        row = await self.loyalty_repo.get_loyalty_by_telegram_id(telegram_id)
        return int(row.balance) if row else 0

    async def get_nearest_burn(self, telegram_id: int) -> Optional[dict]:
        lots = await self.bonus_lots_repo.get_active_lots_fifo(
            telegram_id=telegram_id,
            limit=None
        )

        if not lots:
            return None

        nearest_dt = lots[0].expires_at
        points = sum(
            lot.amount_left
            for lot in lots
            if lot.expires_at == nearest_dt
        )

        return {
            "burn_date": nearest_dt,
            "points": int(points)
        }

    async def get_history(self, telegram_id: int) -> Sequence[HistoryItem] | None:
        operations = await self.operations_repo.get_history(telegram_id)

        #response history pattern:
        # [<database.models.Operations object at 0x7aadbf5b77d0>, <database.models.Operations object at 0x7aadbf5b7800>, <database.models.Operations object at 0x7aadbf5b7830>]"

        if not operations:
            return None

        return [
            HistoryItem.model_validate(op)
            for op in operations
        ]

    async def create_token(self, telegram_id: int) -> dict[str, str | datetime]:
        old_token = await self.spend_intent_repo.get_data_token_by_tg_id(telegram_id)
        if old_token:
            await self.spend_intent_repo.update_used_intent(token=old_token.token, used_at=datetime.utcnow(), admin_id=1)

        token = secrets.token_urlsafe(16)
        expires_at = datetime.utcnow() + timedelta(minutes=5)
        token = await self.spend_intent_repo.create(telegram_id=telegram_id, token=token, expires_at=expires_at )

        return {
            "token": token.token,
            "expires_at": token.expires_at
        }