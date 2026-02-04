import logging
from datetime import datetime, timezone
from typing import List, Optional

import aiohttp
from bs4 import BeautifulSoup

from bot.collectors.base import Article, BaseCollector

logger = logging.getLogger(__name__)


class JobsCollector(BaseCollector):
    """Collecteur de veille sur le marché du travail des développeurs web en France."""

    name = "Marché de l'Emploi Web en France"
    emoji = "💼"
    feeds = {
        "Journal du Net - Emploi": "https://www.journaldunet.com/rss/emploi/",
        "LesJeudis Tech": "https://www.lesjeudis.com/blog/feed",
        "BlogDuModérateur": "https://www.blogdumoderateur.com/feed/",
        "FrenchWeb Jobs": "https://www.frenchweb.fr/feed",
        "Maddyness": "https://www.maddyness.com/feed/",
    }

    # Additional job board URLs to scrape for stats
    JOB_BOARD_URLS = {
        "Indeed France": "https://emplois.indeed.fr/emplois?q=d%C3%A9veloppeur+web&l=France",
        "Welcome to the Jungle": "https://www.welcometothejungle.com/fr/jobs?query=d%C3%A9veloppeur%20web&refinementList%5Boffices.country_code%5D%5B%5D=FR",
    }

    async def collect(self) -> List[Article]:
        """Collect job market articles from RSS feeds and job boards."""
        articles = await super().collect()

        # Add job market summary from scraping
        job_stats = await self._scrape_job_stats()
        if job_stats:
            articles.insert(
                0,
                Article(
                    title="📊 Aperçu du marché — Offres développeur web en France",
                    url="",
                    source="Agrégation",
                    published=datetime.now(timezone.utc).strftime("%d/%m/%Y"),
                    summary=job_stats,
                ),
            )

        return articles

    async def _scrape_job_stats(self) -> str:
        """Try to get a quick summary of job market activity."""
        stats_parts = []

        async with aiohttp.ClientSession() as session:
            for name, url in self.JOB_BOARD_URLS.items():
                try:
                    headers = {
                        "User-Agent": (
                            "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
                            "(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
                        )
                    }
                    async with session.get(
                        url,
                        timeout=aiohttp.ClientTimeout(total=10),
                        headers=headers,
                    ) as resp:
                        if resp.status == 200:
                            text = await resp.text()
                            soup = BeautifulSoup(text, "html.parser")
                            count = self._extract_job_count(soup, name)
                            if count:
                                stats_parts.append(f"{name}: ~{count} offres actives")
                except Exception as e:
                    logger.debug("Could not scrape %s: %s", name, e)

        if stats_parts:
            return " | ".join(stats_parts)
        return ""

    @staticmethod
    def _extract_job_count(soup: BeautifulSoup, source: str) -> Optional[str]:
        """Try to extract job count from page HTML."""
        # Indeed shows count in search results header
        if "Indeed" in source:
            count_elem = soup.find("div", {"id": "searchCountPages"})
            if count_elem:
                text = count_elem.get_text(strip=True)
                # Extract number from text like "Page 1 de 1 234 emplois"
                import re

                match = re.search(r"([\d\s]+)\s*emplois?", text)
                if match:
                    return match.group(1).strip()

        # Generic: look for any result count pattern
        import re

        text = soup.get_text()
        patterns = [
            r"([\d\s.,]+)\s*(?:résultats?|offres?|emplois?|postes?)",
            r"(?:résultats?|offres?|emplois?|postes?)\s*[:\s]*([\d\s.,]+)",
        ]
        for pattern in patterns:
            match = re.search(pattern, text)
            if match:
                num = match.group(1).strip().replace(" ", "")
                if num.isdigit() and int(num) > 0:
                    return num

        return None
