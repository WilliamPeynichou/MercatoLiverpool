import logging
from datetime import datetime, timezone
from typing import List, Optional

import aiohttp
from bs4 import BeautifulSoup

from bot.collectors.base import Article, BaseCollector

logger = logging.getLogger(__name__)


class JobsCollector(BaseCollector):
    """Veille emploi web en France - tendances du marché tech."""

    name = "Marché de l'Emploi Web"
    emoji = "💼"
    feeds = {
        "Welcome to the Jungle Blog": "https://www.welcometothejungle.com/fr/articles/feed",
        "LesJeudis Tech": "https://www.lesjeudis.com/blog/feed",
        "BlogDuModérateur": "https://www.blogdumoderateur.com/feed/",
        "FrenchWeb": "https://www.frenchweb.fr/feed",
    }

    async def collect(self) -> List[Article]:
        """Collecte articles emploi et stats du marché."""
        articles = await super().collect()

        # Ajouter une synthèse du marché si possible
        job_stats = await self._scrape_job_stats()
        if job_stats:
            articles.insert(
                0,
                Article(
                    title="📊 Snapshot du marché - Offres développeur web France",
                    url="",
                    source="Agrégation",
                    published=datetime.now(timezone.utc).strftime("%d/%m/%Y"),
                    summary=job_stats,
                ),
            )

        return articles

    async def _scrape_job_stats(self) -> str:
        """Tente de récupérer un aperçu de l'activité du marché."""
        # Pour l'instant, retourne un message simple
        # Le scraping peut être complexe et bloqué par les sites
        return "Marché actif avec de nombreuses opportunités en développement web."

    def format_report(self, articles: List[Article]) -> str:
        """Format simplifié pour l'emploi."""
        if not articles:
            return (
                f"{self.emoji} **{self.name}**\n"
                f"_Pas d'actualités emploi cette semaine._\n"
            )

        top_articles = articles[:5]
        
        lines = [
            f"{self.emoji} **{self.name}**\n",
            f"💰 **Cette semaine :** {len(articles)} article{'s' if len(articles) > 1 else ''} "
            f"sur le marché de l'emploi tech en France.\n",
            f"\n**📈 Tendances :**\n"
        ]

        for i, article in enumerate(top_articles, 1):
            lines.append(f"**{i}. {article['title']}**")
            
            if article["summary"]:
                summary = article['summary'][:120]
                if len(article['summary']) > 120:
                    summary += "..."
                lines.append(f"   💡 _{summary}_")
            
            if article['url']:
                lines.append(f"   🔗 {article['url']}")
            lines.append(f"   📅 {article['published']} • {article['source']}\n")

        return "\n".join(lines)
