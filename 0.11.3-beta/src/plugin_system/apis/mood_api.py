import asyncio
from typing import Optional

from src.common.logger import get_logger
# mood_manager removed

logger = get_logger("mood_api")


async def get_mood_by_chat_id(chat_id: str) -> Optional[float]:
    chat_mood = mood_manager.get_mood_by_chat_id(chat_id)
    mood = asyncio.create_task(chat_mood.get_mood())
    return mood
