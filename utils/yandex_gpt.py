import aiohttp
import logging
from typing import Optional
from config import YANDEX_API_KEY, YANDEX_FOLDER_ID

logger = logging.getLogger(__name__)

API_URL = "https://llm.api.cloud.yandex.net/foundationModels/v1/completion"


async def generate_with_yandex(
    system_prompt: str,
    user_prompt: str,
    temperature: float = 0.7,
    max_tokens: int = 700
) -> Optional[str]:
    if not YANDEX_API_KEY or not YANDEX_FOLDER_ID:
        logger.warning("Yandex credentials not set")
        return None

    headers = {
        "Authorization": f"Api-Key {YANDEX_API_KEY}",
        "Content-Type": "application/json"
    }

    payload = {
        "modelUri": f"gpt://{YANDEX_FOLDER_ID}/yandexgpt-lite",
        "completionOptions": {
            "stream": False,
            "temperature": temperature,
            "maxTokens": str(max_tokens)
        },
        "messages": [
            {"role": "system", "text": system_prompt},
            {"role": "user", "text": user_prompt}
        ]
    }

    try:
        timeout = aiohttp.ClientTimeout(total=40)
        async with aiohttp.ClientSession(timeout=timeout) as session:
            async with session.post(API_URL, headers=headers, json=payload) as resp:
                data = await resp.json()
                if resp.status != 200:
                    logger.error(f"YandexGPT {resp.status}: {data}")
                    return None
                return data["result"]["alternatives"][0]["message"]["text"].strip()
    except Exception as e:
        logger.warning(f"YandexGPT unavailable: {e}")
        return None
