from typing import Sequence
from datetime import datetime

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from ..models import BonusLots


class BonusLotsRepository:
    """
    Репозиторий для работы с начисленными баллами (bonus lots)
    """

    def __init__(self, session: AsyncSession):
        self.session = session

    async def create(
        self,
        telegram_id: int,
        amount: int,
        expires_at: datetime,
    ) -> BonusLots:
        """Создать новый lot начисления"""

        lot = BonusLots(
            telegram_id=int(telegram_id),
            amount_total=int(amount),
            amount_left=int(amount),
            expires_at=expires_at,
        )

        self.session.add(lot)
        await self.session.commit()
        await self.session.refresh(lot)
        return lot

    async def get_active_lots_fifo(
        self,
        telegram_id: int,
        limit: int = None,
    ) -> Sequence[BonusLots]:
        """
        Получить активные lot'ы пользователя
        (FIFO — от самых старых к новым)
        """

        result = await self.session.execute(
            select(BonusLots)
            .where(
                BonusLots.telegram_id == int(telegram_id),
                BonusLots.amount_left > 0,
                BonusLots.expires_at > datetime.utcnow(),
            )
            .order_by(BonusLots.expires_at.asc())
            .limit(limit)
        )

        return result.scalars().all()

    async def get_expired_lots(
        self,
        telegram_id: int,
    ) -> Sequence[BonusLots]:
        """Получить все просроченные lot'ы с остатком"""

        result = await self.session.execute(
            select(BonusLots)
            .where(
                BonusLots.telegram_id == int(telegram_id),
                BonusLots.amount_left > 0,
                BonusLots.expires_at <= datetime.utcnow(),
            )
        )

        return result.scalars().all()

    async def update(self, lot: BonusLots) -> BonusLots:
        """Обновить lot (после списания или сгорания)"""

        self.session.add(lot)
        await self.session.commit()
        await self.session.refresh(lot)
        return lot
