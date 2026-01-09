from fastapi import APIRouter, Depends

from api.deps import get_current_user, get_loyalty_service
from api.services.loyalty_service import LoyaltyService
from api.models.loyalty import (
    BalanceResponse,
    BurnedPointsResponse, HistoryResponse, SpendIntentResponse,
)

router = APIRouter(
    prefix="/user/loyalty",
    tags=["User Loyalty"]
)


@router.get("/balance", response_model=BalanceResponse)
async def balance(
        user=Depends(get_current_user),
        service: LoyaltyService = Depends(get_loyalty_service),
):
    balance = await service.get_balance(user["telegram_id"])
    return BalanceResponse(balance=balance)


@router.get("/burned-points", response_model=BurnedPointsResponse)
async def burned_points(
        user=Depends(get_current_user),
        service: LoyaltyService = Depends(get_loyalty_service),
):
    data = await service.get_nearest_burn(user["telegram_id"])

    if not data:
        return BurnedPointsResponse(
            burn_date=None,
            points=None
        )

    return BurnedPointsResponse(**data)


@router.get("/history", response_model=HistoryResponse)
async def burned_points(
        user=Depends(get_current_user),
        service: LoyaltyService = Depends(get_loyalty_service),
):
    data = await service.get_history(user["telegram_id"])

    if not data:
        return HistoryResponse(
            history=None
        )
    else:
        return HistoryResponse(history=data)


@router.post("/spend-intent", response_model=SpendIntentResponse)
async def burned_points(
        user=Depends(get_current_user),
        service: LoyaltyService = Depends(get_loyalty_service),
):
    data = await service.create_token(user["telegram_id"])
    return SpendIntentResponse(**data)
