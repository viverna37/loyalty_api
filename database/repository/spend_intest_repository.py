from datetime import datetime
from typing import Sequence

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from ..models import SpendIntents


class SpendIntentRepository:
    """
    Репозиторий для работы с токенами qr кодов
    """

    def __init__(self, session: AsyncSession):
        self.session = session

    async def create(
            self,
            telegram_id: int,
            token: str,
            expires_at: datetime
    ) -> SpendIntents:
        """Создать новый токен"""

        spend = SpendIntents(
            telegram_id=int(telegram_id),
            token=token,
            expires_at=expires_at
        )

        self.session.add(spend)
        await self.session.commit()
        await self.session.refresh(spend)
        return spend

    async def get_data_token(
            self,
            token: str
    ) -> SpendIntents | None:
        """Получить запись по токену"""

        result = await self.session.execute(
            select(SpendIntents)
            .where(SpendIntents.token == token)

        )

        return result.scalar_one_or_none()

    async def get_data_token_by_tg_id(
            self,
            telegram_id: int
    ) -> SpendIntents | None:
        """Получить запись по telegram_id"""

        result = await self.session.execute(
            select(SpendIntents)
            .where(SpendIntents.telegram_id == int(telegram_id)).order_by(SpendIntents.created_at.desc()).limit(1)
        )

        return result.scalar_one_or_none()

    async def update_used_intent(
            self,
            token: str,
            used_at: datetime,
            admin_id: int
    ) -> SpendIntents | None:
        """Пометить интент как использованный, допустим системный user_id = 1, при инвалидации старого токена в целях создания нового"""

        result = await self.session.execute(select(SpendIntents).where(SpendIntents.token == token))
        res: SpendIntents = result.scalar_one_or_none()

        if not res:
            return None

        res.used_at = used_at
        res.used_by_admin_id = admin_id

        await self.session.commit()
        await self.session.refresh(res)
        return res
