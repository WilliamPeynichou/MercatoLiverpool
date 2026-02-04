"""Génération du rapport de veille hebdomadaire."""

import asyncio
import logging
from datetime import datetime, timezone

from bot.collectors import (
    AICollector,
    FrameworksCollector,
    JobsCollector,
    SecurityCollector,
)

logger = logging.getLogger(__name__)

COLLECTORS = [
    AICollector(),
    FrameworksCollector(),
    SecurityCollector(),
    JobsCollector(),
]

SEPARATOR = "\n" + "━" * 40 + "\n\n"


async def generate_report() -> str:
    """Generate the full weekly watch report."""
    now = datetime.now(timezone.utc)
    date_str = now.strftime("%d/%m/%Y")

    header = (
        f"# 📋 Rapport de Veille Hebdomadaire\n"
        f"**Semaine du {date_str}**\n\n"
        f"━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n\n"
    )

    sections: list[str] = []

    # Run all collectors concurrently
    results = await asyncio.gather(
        *[collector.collect() for collector in COLLECTORS],
        return_exceptions=True,
    )

    for collector, result in zip(COLLECTORS, results):
        if isinstance(result, Exception):
            logger.error("Collector %s failed: %s", collector.name, result)
            sections.append(
                f"{collector.emoji} **{collector.name}**\n"
                f"_Erreur lors de la collecte: {result}_\n"
            )
        else:
            sections.append(collector.format_report(result))

    footer = (
        "\n━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n"
        "🤖 *Bot de veille — Rapport automatique*\n"
        f"*Généré le {now.strftime('%d/%m/%Y à %H:%M')} UTC*"
    )

    report = header + SEPARATOR.join(sections) + footer
    return report
