from fastapi import APIRouter, Depends
from fastapi import Request, HTTPException

from api.deps import get_user_service, verify_service_code
from api.models.auth import TelegramAuthResponse, TelegramAuthRequest
from api.services.user_service import UserService

router = APIRouter(
    prefix="/user/auth",
    tags=["User auth"]
)

@router.post("/auth", response_model=TelegramAuthResponse, dependencies=[Depends(verify_service_code)])
async def auth(
        auth_data: TelegramAuthRequest,
        service: UserService = Depends(get_user_service),
):
    data = await service.create_user(telegram_id= auth_data.telegram_id, full_name=auth_data.full_name, username=auth_data.username)
    return TelegramAuthResponse(**data)


