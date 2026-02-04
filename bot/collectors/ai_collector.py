from bot.collectors.base import BaseCollector


class AICollector(BaseCollector):
    """Collecteur de veille sur l'Intelligence Artificielle."""

    name = "Intelligence Artificielle"
    emoji = "🤖"
    feeds = {
        "OpenAI Blog": "https://openai.com/blog/rss.xml",
        "Google AI Blog": "https://blog.google/technology/ai/rss/",
        "Hugging Face Blog": "https://huggingface.co/blog/feed.xml",
        "MIT Tech Review AI": "https://www.technologyreview.com/topic/artificial-intelligence/feed",
        "The Verge AI": "https://www.theverge.com/rss/ai-artificial-intelligence/index.xml",
        "Towards Data Science": "https://towardsdatascience.com/feed",
        "AI News": "https://www.artificialintelligence-news.com/feed/",
        "VentureBeat AI": "https://venturebeat.com/category/ai/feed/",
        "Anthropic Blog": "https://www.anthropic.com/research/rss.xml",
        "DeepMind Blog": "https://deepmind.google/blog/rss.xml",
    }
