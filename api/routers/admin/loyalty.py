from fastapi import APIRouter, Depends
from api.deps import get_current_admin

router = APIRouter(
    prefix="/admin/loyalty",
    tags=["Admin Loyalty"]
)

@router.get("/stats")
async def stats(admin=Depends(get_current_admin)):
    return {
        "telegram_id": admin["telegram_id"],
        "role": "admin"
    }
