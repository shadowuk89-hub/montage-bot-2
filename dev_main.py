"""Local development entrypoint (polling only)."""

import asyncio
import logging
import os
import sys

os.environ.setdefault("APP_ENV", "dev")

try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass

from core.runner import run_polling, setup_logging

logger = logging.getLogger(__name__)


async def main() -> None:
    setup_logging(dev=True)

    try:
        await run_polling(dev=True)
    except ValueError as exc:
        logger.error("%s", exc)
        logger.error(
            "Create .env with BOT_TOKEN=... or DEV_BOT_TOKEN=..."
        )
        sys.exit(1)


if __name__ == "__main__":
    asyncio.run(main())