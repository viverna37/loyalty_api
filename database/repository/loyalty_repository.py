from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from ..models import Loyalty


class LoyaltyRepository:
    """
    Репозиторий для работы с балансами
    """

    def __init__(self, session: AsyncSession):
        self.session = session

    async def create(self, telegram_id: int) -> Loyalty:
        """Создать нового пользователя"""
        data = await LoyaltyRepository.get_loyalty_by_telegram_id(self, telegram_id)
        if not data:
            loyalty = Loyalty(
                telegram_id=int(telegram_id),
            )
            self.session.add(loyalty)
            await self.session.commit()
            await self.session.refresh(loyalty)
            return loyalty
        return data

    async def get_loyalty_by_telegram_id(self, telegram_id: int) -> Loyalty | None:
        """Найти запись баланса пользователя по telegram id"""
        result = await self.session.execute(
            select(Loyalty).where(Loyalty.telegram_id == int(telegram_id))
        )
        return result.scalar_one_or_none()

    async def increment_balance(self, telegram_id: int, amount: int) -> Loyalty | None:
        """Обновить баланс пользователя"""
        result = await self.session.execute(
            select(Loyalty).where(Loyalty.telegram_id == int(telegram_id))
        )
        loyalty: Loyalty = result.scalar_one_or_none()
        loyalty.balance += int(amount)

        await self.session.commit()
        await self.session.refresh(loyalty)
        return loyalty

    async def decrement_balance(self, telegram_id: int, amount: int) -> Loyalty | None:
        """Обновить баланс пользователя"""
        result = await self.session.execute(
            select(Loyalty).where(Loyalty.telegram_id == int(telegram_id))
        )
        loyalty: Loyalty = result.scalar_one_or_none()
        loyalty.balance -= int(amount)

        await self.session.commit()
        await self.session.refresh(loyalty)
        return loyalty
