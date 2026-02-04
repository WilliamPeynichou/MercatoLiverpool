from typing import List
from bot.collectors.base import BaseCollector, Article


class SecurityCollector(BaseCollector):
    """Veille sécurité - vulnérabilités, alertes et bonnes pratiques pour devs."""

    name = "Sécurité & Vulnérabilités"
    emoji = "🔒"
    feeds = {
        # Sources françaises prioritaires
        "CERT-FR Alertes": "https://www.cert.ssi.gouv.fr/alerte/feed/",
        "CERT-FR Avis": "https://www.cert.ssi.gouv.fr/avis/feed/",
        
        # Sources internationales majeures
        "The Hacker News": "https://feeds.feedburner.com/TheHackersNews",
        "Krebs on Security": "https://krebsonsecurity.com/feed/",
        "Bleeping Computer": "https://www.bleepingcomputer.com/feed/",
        
        # Recherche et outils
        "OWASP": "https://owasp.org/feed.xml",
        "PortSwigger": "https://portswigger.net/research/rss",
    }
    
    def format_report(self, articles: List[Article]) -> str:
        """Format adapté pour les alertes de sécurité."""
        if not articles:
            return (
                f"{self.emoji} **{self.name}**\n"
                f"_Aucune alerte majeure cette semaine._\n"
            )

        top_articles = articles[:5]
        
        lines = [
            f"{self.emoji} **{self.name}**\n",
            f"⚠️ **Cette semaine :** {len(articles)} alerte{'s' if len(articles) > 1 else ''} "
            f"et mise{'s' if len(articles) > 1 else ''} à jour de sécurité.\n",
            f"\n**🛡️ Points d'attention :**\n"
        ]

        for i, article in enumerate(top_articles, 1):
            lines.append(f"**{i}. {article['title']}**")
            
            if article["summary"]:
                summary = article['summary'][:120]
                if len(article['summary']) > 120:
                    summary += "..."
                lines.append(f"   ⚠️ _{summary}_")
            
            lines.append(f"   🔗 {article['url']}")
            lines.append(f"   📅 {article['published']} • {article['source']}\n")

        return "\n".join(lines)
