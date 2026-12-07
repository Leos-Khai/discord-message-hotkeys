# Discord Canary runs as "DiscordCanary.exe"; NVDA loads this module for it.
# Same accessibility tree as the stable client, so reuse its app module whole.
from .discord import AppModule  # noqa: F401
