import asyncio
import logging
from abc import ABC, abstractmethod
from datetime import datetime, timedelta, timezone
from typing import TypedDict, Optional, Dict, List

import aiohttp
import feedparser

from bot.config import LOOKBACK_DAYS

logger = logging.getLogger(__name__)


class Article(TypedDict):
    title: str
    url: str
    source: str
    published: str
    summary: str


class BaseCollector(ABC):
    """Base class for all news collectors."""

    name: str = "Base"
    emoji: str = "📰"
    feeds: Dict[str, str] = {}

    async def collect(self) -> List[Article]:
        """Collect articles from all configured RSS feeds."""
        cutoff = datetime.now(timezone.utc) - timedelta(days=LOOKBACK_DAYS)
        articles: List[Article] = []

        async with aiohttp.ClientSession() as session:
            tasks = [
                self._fetch_feed(session, source_name, url, cutoff)
                for source_name, url in self.feeds.items()
            ]
            results = await asyncio.gather(*tasks, return_exceptions=True)

        for result in results:
            if isinstance(result, Exception):
                logger.warning("Feed fetch failed: %s", result)
                continue
            articles.extend(result)

        articles.sort(key=lambda a: a["published"], reverse=True)
        return articles

    async def _fetch_feed(
        self,
        session: aiohttp.ClientSession,
        source_name: str,
        url: str,
        cutoff: datetime,
    ) -> List[Article]:
        """Fetch and parse a single RSS feed."""
        articles: List[Article] = []
        try:
            async with session.get(url, timeout=aiohttp.ClientTimeout(total=15)) as resp:
                if resp.status != 200:
                    logger.warning("HTTP %d for %s", resp.status, url)
                    return articles
                text = await resp.text()
        except Exception as e:
            logger.warning("Error fetching %s: %s", url, e)
            return articles

        feed = feedparser.parse(text)

        for entry in feed.entries:
            published = self._parse_date(entry)
            if published and published < cutoff:
                continue

            summary = ""
            if hasattr(entry, "summary"):
                summary = self._clean_html(entry.summary)
            if len(summary) > 200:
                summary = summary[:197] + "..."

            articles.append(
                Article(
                    title=entry.get("title", "Sans titre"),
                    url=entry.get("link", ""),
                    source=source_name,
                    published=published.strftime("%d/%m/%Y") if published else "N/A",
                    summary=summary,
                )
            )

        return articles

    @staticmethod
    def _parse_date(entry) -> Optional[datetime]:
        """Extract publication date from a feed entry."""
        for attr in ("published_parsed", "updated_parsed"):
            parsed = getattr(entry, attr, None)
            if parsed:
                from time import mktime

                return datetime.fromtimestamp(mktime(parsed), tz=timezone.utc)
        return None

    @staticmethod
    def _clean_html(text: str) -> str:
        """Remove HTML tags from text."""
        from bs4 import BeautifulSoup

        return BeautifulSoup(text, "html.parser").get_text(separator=" ", strip=True)

    def format_report(self, articles: List[Article]) -> str:
        """Format collected articles into a readable report section."""
        if not articles:
            return f"{self.emoji} **{self.name}**\n_Aucune actualité cette semaine._\n"

        # Limiter à 5 articles max pour une lecture digeste
        top_articles = articles[:5]
        
        lines = [
            f"{self.emoji} **{self.name}**\n",
            f"📊 *{len(articles)} articles collectés — Top {len(top_articles)} de la semaine*\n"
        ]

        # Synthèse rapide des thèmes
        lines.append(self._generate_summary(top_articles))
        lines.append("\n**📌 Articles principaux :**\n")

        for i, article in enumerate(top_articles, 1):
            # Format plus compact et lisible
            lines.append(f"**{i}. {article['title']}**")
            if article["summary"]:
                # Limiter le résumé à 150 caractères pour plus de clarté
                summary = article['summary'][:150]
                if len(article['summary']) > 150:
                    summary += "..."
                lines.append(f"   💡 _{summary}_")
            lines.append(f"   🔗 [Lire l'article]({article['url']})")
            lines.append(f"   📅 {article['published']} • {article['source']}\n")

        return "\n".join(lines)

    def _generate_summary(self, articles: List[Article]) -> str:
        """Génère une synthèse des articles."""
        if not articles:
            return ""
        
        # Compter les sources uniques
        sources = set(article['source'] for article in articles)
        
        summary_parts = [
            f"🔍 **En bref :** Cette semaine, {len(articles)} actualités de {len(sources)} sources.",
        ]
        
        # Ajouter une phrase d'accroche basée sur le nombre d'articles
        if len(articles) >= 10:
            summary_parts.append("Semaine très active dans ce domaine !")
        elif len(articles) >= 5:
            summary_parts.append("Belle activité cette semaine.")
        
        return " ".join(summary_parts)
