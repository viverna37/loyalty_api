from typing import Sequence

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from ..models import Operations


class OperationsRepository:
    """
    Репозиторий для работы с операциями (история баллов)
    """

    def __init__(self, session: AsyncSession):
        self.session = session

    async def create(
        self,
        telegram_id: int,
        type: str,
        amount: int,
        reason: str,
    ) -> Operations:
        """Создать новую операцию"""

        operation = Operations(
            telegram_id=int(telegram_id),
            type=type,
            amount=int(amount),
            reason=reason,
        )

        self.session.add(operation)
        await self.session.commit()
        await self.session.refresh(operation)
        return operation

    async def get_history(
        self,
        telegram_id: int,
        limit: int = 20,
        offset: int = 0,
    ) -> Sequence[Operations]:
        """Получить историю операций пользователя"""

        result = await self.session.execute(
            select(Operations)
            .where(Operations.telegram_id == int(telegram_id))
            .order_by(Operations.created_at.desc())
            .limit(limit)
            .offset(offset)
        )

        return result.scalars().all()

