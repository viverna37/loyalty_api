from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from ..models import User


class UserRepository:
    """
    Репозиторий для работы с пользователями
    """
    def __init__(self, session: AsyncSession):
        self.session = session

    async def create(self, telegram_id: int, full_name: str, username: str = None) -> User:
        """Создать нового пользователя"""
        user_data = await UserRepository.get_user_by_telegram_id(self, telegram_id)
        if not user_data:
            user = User(
                telegram_id=int(telegram_id),
                username=username,
                full_name=full_name
            )
            self.session.add(user)
            await self.session.commit()
            await self.session.refresh(user)
            return user
        return user_data

    async def get_user_by_telegram_id(self, telegram_id: int) -> User | None:
        """Найти пользователя по telegram_id"""
        result = await self.session.execute(
            select(User).where(User.telegram_id == int(telegram_id))
        )
        return result.scalar_one_or_none()