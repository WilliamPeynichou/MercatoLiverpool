from typing import List
from bot.collectors.base import BaseCollector, Article


class AICollector(BaseCollector):
    """Collecteur de veille IA pour développeurs - Nouveaux modèles et outils de code."""

    name = "IA pour Développeurs"
    emoji = "🤖"
    feeds = {
        # Sources officielles des principaux labs IA
        "OpenAI": "https://openai.com/blog/rss.xml",
        "Anthropic": "https://www.anthropic.com/research/rss.xml",
        "Google AI": "https://blog.google/technology/ai/rss/",
        "Hugging Face": "https://huggingface.co/blog/feed.xml",
        
        # Sources tech généralistes avec focus IA
        "GitHub Blog": "https://github.blog/feed/",
        "The Verge AI": "https://www.theverge.com/rss/ai-artificial-intelligence/index.xml",
    }
    
    # Mots-clés pour filtrer les articles pertinents pour les devs
    DEV_KEYWORDS = [
        # Modèles de code
        "codex", "copilot", "code", "coding", "programming", "developer",
        "github", "cursor", "codeium", "tabnine", "replit",
        
        # APIs et outils
        "api", "sdk", "library", "framework", "tool", "plugin",
        "vscode", "ide", "editor",
        
        # Modèles spécifiques
        "gpt", "claude", "gemini", "llama", "mistral", "phi",
        "chatgpt", "o1", "o3", "claude", "Sonnet", "So"
        
        # Techniques liées au dev
        "fine-tuning", "prompt", "agent", "function calling",
        "embeddings", "rag", "retrieval",
        
        # Annonces de produits
        "launch", "release", "announcing", "introduce", "new model",
        "version", "update", "disponible",
    ]
    
    async def collect(self) -> List[Article]:
        """Collecte les articles IA et filtre ceux liés au développement."""
        articles = await super().collect()
        
        # Filtrer pour ne garder que les articles pertinents pour les devs
        filtered_articles = []
        for article in articles:
            if self._is_dev_relevant(article):
                filtered_articles.append(article)
        
        return filtered_articles
    
    def _is_dev_relevant(self, article: Article) -> bool:
        """Vérifie si l'article est pertinent pour les développeurs."""
        # Combiner titre et résumé pour la recherche
        text = f"{article['title']} {article['summary']}".lower()
        
        # Vérifier si au moins un mot-clé est présent
        return any(keyword.lower() in text for keyword in self.DEV_KEYWORDS)
    
    def format_report(self, articles: List[Article]) -> str:
        """Formate le rapport avec un focus développeur."""
        if not articles:
            return (
                f"{self.emoji} **{self.name}**\n"
                f"_Pas de nouveaux modèles ou outils cette semaine._\n"
            )

        # Limiter à 5 articles max
        top_articles = articles[:5]
        
        lines = [
            f"{self.emoji} **{self.name}**\n",
            f"🔍 **Cette semaine :** {len(articles)} actualité{'s' if len(articles) > 1 else ''} "
            f"sur les nouveaux modèles et outils IA pour le code.\n",
            f"\n**🚀 Nouveautés de la semaine :**\n"
        ]

        for i, article in enumerate(top_articles, 1):
            # Format simplifié et direct
            lines.append(f"**{i}. {article['title']}**")
            
            if article["summary"]:
                # Résumé court et impactant
                summary = article['summary'][:120]
                if len(article['summary']) > 120:
                    summary += "..."
                lines.append(f"   💡 _{summary}_")
            
            lines.append(f"   🔗 {article['url']}")
            lines.append(f"   📅 {article['published']} • {article['source']}\n")

        return "\n".join(lines)
