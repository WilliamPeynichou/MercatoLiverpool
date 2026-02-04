"""Génération du rapport de veille hebdomadaire."""

import asyncio
import logging
from datetime import datetime, timezone
from typing import List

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

SEPARATOR = "\n" + "━" * 50 + "\n\n"


async def generate_report() -> str:
    """Génère le rapport de veille hebdomadaire complet."""
    now = datetime.now(timezone.utc)
    date_str = now.strftime("%d/%m/%Y")

    header = (
        f"# 📰 Veille Tech Hebdomadaire\n\n"
        f"**📅 Semaine du {date_str}**\n\n"
        f"Voici les nouveautés de la semaine ! 🚀\n\n"
        f"{'━' * 50}\n\n"
    )

    sections: List[str] = []

    # Exécuter tous les collecteurs en parallèle
    results = await asyncio.gather(
        *[collector.collect() for collector in COLLECTORS],
        return_exceptions=True,
    )

    total_articles = 0
    for collector, result in zip(COLLECTORS, results):
        if isinstance(result, Exception):
            logger.error("Erreur collecteur %s: %s", collector.name, result)
            sections.append(
                f"{collector.emoji} **{collector.name}**\n"
                f"_❌ Erreur lors de la collecte des données_\n"
            )
        else:
            sections.append(collector.format_report(result))
            if not isinstance(result, Exception):
                total_articles += len(result)

    footer = (
        f"\n{'━' * 50}\n\n"
        f"_Rapport généré le {now.strftime('%d/%m/%Y à %H:%M')}_\n"
        f"💡 Tapez `!aide` pour voir toutes les commandes"
    )

    report = header + SEPARATOR.join(sections) + footer
    return report
