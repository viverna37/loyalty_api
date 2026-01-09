from typing import Optional

from database.models import User, Loyalty
from database.repository.loyalty_repository import LoyaltyRepository
from database.repository.user_repository import UserRepository


class UserService:
    def __init__(
            self,
            user_repo: UserRepository,
            loyalty_repo: LoyaltyRepository
    ):
        self.user_repo = user_repo
        self.loyalty_repo = loyalty_repo

    async def get_user(self, telegram_id: int) -> User | bool:
        row = await self.user_repo.get_user_by_telegram_id(telegram_id)
        return row if row else False

    async def create_user(self, telegram_id: int, full_name: str, username: str) -> dict[str, User | Loyalty]:
        new_user = await self.user_repo.create(int(telegram_id), full_name, username)
        new_loyalty = await self.loyalty_repo.create(int(telegram_id))
        return {
            "user": new_user,
            "loyalty": new_loyalty
        }
