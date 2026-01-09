from aiogram.utils.web_app import safe_parse_webapp_init_data, WebAppInitData
from aiogram.exceptions import TelegramAPIError


def verify_init_data(init_data: str, bot_token: str) -> WebAppInitData:
    """
    Эталонная проверка initData Telegram WebApp.
    """
    try:
        data = safe_parse_webapp_init_data(
            token=bot_token,
            init_data=init_data
        )
    except Exception as e:
        raise ValueError(f"Invalid initData: {e}")

    return data
