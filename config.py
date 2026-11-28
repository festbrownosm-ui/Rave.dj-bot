"""Centralized environment configuration for the Rave.dj Discord Bot."""

from __future__ import annotations

import os
from dataclasses import dataclass, field
from pathlib import Path

from dotenv import load_dotenv

# Load .env from project root if present
load_dotenv(Path(__file__).resolve().parent / ".env")


def _parse_guild_ids(raw: str) -> list[int]:
    ids: list[int] = []
    for part in raw.split(","):
        cleaned = part.strip()
        if cleaned.isdigit():
            ids.append(int(cleaned))
    return ids


@dataclass(slots=True)
class BotConfig:
    """Typed runtime configuration loaded from environment variables."""

    discord_token: str = field(default_factory=lambda: os.getenv("DISCORD_TOKEN", "").strip())
    dev_guild_ids: list[int] = field(
        default_factory=lambda: _parse_guild_ids(os.getenv("DISCORD_DEV_GUILD_IDS", ""))
    )

    # Rave.dj polling & endpoints
    poll_interval_seconds: float = field(
        default_factory=lambda: max(3.0, float(os.getenv("RAVEDJ_POLL_INTERVAL_SECONDS", "8")))
    )
    mashup_timeout_seconds: float = field(
        default_factory=lambda: float(os.getenv("RAVEDJ_MASHUP_TIMEOUT_SECONDS", "900"))
    )
    mix_timeout_seconds: float = field(
        default_factory=lambda: float(os.getenv("RAVEDJ_MIX_TIMEOUT_SECONDS", "2400"))
    )
    ravedj_base_url: str = field(
        default_factory=lambda: os.getenv("RAVEDJ_BASE_URL", "https://rave.dj").rstrip("/")
    )
    ravedj_api_url: str = field(
        default_factory=lambda: os.getenv("RAVEDJ_API_URL", "https://api.red.wemesh.ca").rstrip("/")
    )
    ravedj_yt_api_url: str = field(
        default_factory=lambda: os.getenv("RAVEDJ_YT_API_URL", "https://api.yt.red.rave.dj").rstrip("/")
    )

    # Voice playback
    default_volume: float = field(
        default_factory=lambda: min(2.0, max(0.05, float(os.getenv("DEFAULT_VOLUME", "0.80"))))
    )
    voice_idle_disconnect_seconds: float = field(
        default_factory=lambda: float(os.getenv("VOICE_IDLE_DISCONNECT_SECONDS", "300"))
    )
    ffmpeg_executable: str = field(
        default_factory=lambda: os.getenv("FFMPEG_EXECUTABLE", "ffmpeg").strip() or "ffmpeg"
    )

    log_level: str = field(
        default_factory=lambda: os.getenv("LOG_LEVEL", "INFO").upper().strip()
    )
    privacy_policy_url: str = field(
        default_factory=lambda: os.getenv(
            "PRIVACY_POLICY_URL",
            "https://github.com/festbrownosm-ui/Rave.dj-bot/blob/main/PRIVACY_POLICY.md",
        ).strip()
    )
    web_server_port: int = field(
        default_factory=lambda: int(os.getenv("PORT", os.getenv("WEB_SERVER_PORT", "8080")))
    )

    def validate_for_discord(self) -> None:
        if not self.discord_token or self.discord_token == "your_discord_bot_token_here":
            raise ValueError(
                "DISCORD_TOKEN is missing! Copy `.env.example` to `.env` and paste your "
                "bot token from https://discord.com/developers/applications."
            )
