"""Utilitaire d'envoi multi-messages pour Discord (limite 2000 caractères)."""

import logging

import discord

from bot.config import DISCORD_MAX_LENGTH

logger = logging.getLogger(__name__)

# Marge de sécurité pour éviter les problèmes d'encodage
SAFE_LIMIT = DISCORD_MAX_LENGTH - 50


def split_message(text: str) -> list[str]:
    """Split a long text into multiple Discord-safe chunks.

    Tries to split on paragraph boundaries first, then on line boundaries,
    and as a last resort on the character limit.
    """
    if len(text) <= SAFE_LIMIT:
        return [text]

    chunks: list[str] = []
    remaining = text

    while remaining:
        if len(remaining) <= SAFE_LIMIT:
            chunks.append(remaining)
            break

        # Find a good split point
        split_at = _find_split_point(remaining)
        chunks.append(remaining[:split_at].rstrip())
        remaining = remaining[split_at:].lstrip("\n")

    return chunks


def _find_split_point(text: str) -> int:
    """Find the best position to split the text."""
    # Try to split at a double newline (paragraph break)
    pos = text.rfind("\n\n", 0, SAFE_LIMIT)
    if pos > SAFE_LIMIT // 2:
        return pos

    # Try to split at a single newline
    pos = text.rfind("\n", 0, SAFE_LIMIT)
    if pos > SAFE_LIMIT // 2:
        return pos

    # Last resort: split at the limit
    return SAFE_LIMIT


async def send_long_message(channel: discord.TextChannel, text: str) -> None:
    """Send a potentially long message as multiple Discord messages."""
    chunks = split_message(text)
    total = len(chunks)

    for i, chunk in enumerate(chunks):
        if total > 1:
            header = f"📄 *({i + 1}/{total})*\n"
            # Make sure adding the header doesn't exceed the limit
            if len(header) + len(chunk) > SAFE_LIMIT:
                chunk = chunk[: SAFE_LIMIT - len(header)]
            chunk = header + chunk

        try:
            await channel.send(chunk)
        except discord.HTTPException as e:
            logger.error("Failed to send message chunk %d/%d: %s", i + 1, total, e)
            raise
