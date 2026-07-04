"""Environment-aware settings (prod: Railway, dev: local)."""

import os
from dataclasses import dataclass
from enum import Enum


# ----------------------------
# ENV
# ----------------------------

class AppEnv(str, Enum):
    PROD = "prod"
    DEV = "dev"


def get_app_env() -> AppEnv:
    value = os.getenv("APP_ENV", "prod").strip().lower()

    if value in ("dev", "development", "local"):
        return AppEnv.DEV

    return AppEnv.PROD


# ----------------------------
# BOT TOKEN
# ----------------------------

def get_bot_token() -> str:
    """
    Берёт токен из env:
    - PROD: BOT_TOKEN
    - DEV: BOT_TOKEN или DEV_BOT_TOKEN
    """

    token = os.getenv("BOT_TOKEN") or os.getenv("DEV_BOT_TOKEN")

    if not token:
        raise ValueError("BOT_TOKEN (or DEV_BOT_TOKEN) is missing")

    return token.strip().strip('"').strip("'")


# ----------------------------
# SETTINGS
# ----------------------------

@dataclass(frozen=True)
class Settings:
    env: AppEnv
    bot_token: str
    contact_username: str
    health_port: int
    use_html_parse_mode: bool


# ----------------------------
# LOAD SETTINGS
# ----------------------------

def load_settings() -> Settings:
    env = get_app_env()

    return Settings(
        env=env,
        bot_token=get_bot_token(),
        contact_username=os.getenv(
            "CONTACT_USERNAME",
            "https://t.me/MN_videomaker",
        ).strip(),
        health_port=int(os.getenv("HEALTH_PORT", "10000")),
        use_html_parse_mode=(env == AppEnv.PROD),
    )
