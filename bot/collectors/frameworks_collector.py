from typing import List
from bot.collectors.base import BaseCollector, Article


class FrameworksCollector(BaseCollector):
    """Veille sur les frameworks et outils web - versions, features, bonnes pratiques."""

    name = "Frameworks & Outils Web"
    emoji = "⚙️"
    feeds = {
        # Frameworks majeurs
        "React": "https://react.dev/rss.xml",
        "Next.js": "https://nextjs.org/blog/rss.xml",
        "Vue.js": "https://blog.vuejs.org/feed.rss",
        "Svelte": "https://svelte.dev/blog/rss.xml",
        
        # Runtime & Backend
        "Node.js": "https://nodejs.org/en/feed/blog.xml",
        "Deno": "https://deno.com/blog/rss.xml",
        
        # Ressources dev web
        "Dev.to": "https://dev.to/feed/tag/webdev",
        "MDN": "https://developer.mozilla.org/en-US/blog/rss.xml",
    }
    
    def format_report(self, articles: List[Article]) -> str:
        """Format simplifié pour les frameworks."""
        if not articles:
            return (
                f"{self.emoji} **{self.name}**\n"
                f"_Pas de nouveautés majeures cette semaine._\n"
            )

        top_articles = articles[:5]
        
        lines = [
            f"{self.emoji} **{self.name}**\n",
            f"🔍 **Cette semaine :** {len(articles)} mise{'s' if len(articles) > 1 else ''} à jour "
            f"et article{'s' if len(articles) > 1 else ''} sur les frameworks web.\n",
            f"\n**📦 Nouveautés :**\n"
        ]

        for i, article in enumerate(top_articles, 1):
            lines.append(f"**{i}. {article['title']}**")
            
            if article["summary"]:
                summary = article['summary'][:120]
                if len(article['summary']) > 120:
                    summary += "..."
                lines.append(f"   💡 _{summary}_")
            
            lines.append(f"   🔗 {article['url']}")
            lines.append(f"   📅 {article['published']} • {article['source']}\n")

        return "\n".join(lines)
