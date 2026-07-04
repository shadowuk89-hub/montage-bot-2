"""Deprecated local runner — use dev_main.py instead."""

import asyncio
import warnings

warnings.warn(
    "bot.py is deprecated; run: python dev_main.py",
    DeprecationWarning,
    stacklevel=1,
)

from dev_main import main

if __name__ == "__main__":
    asyncio.run(main())
