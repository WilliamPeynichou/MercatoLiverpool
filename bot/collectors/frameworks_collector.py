from bot.collectors.base import BaseCollector


class FrameworksCollector(BaseCollector):
    """Collecteur de veille sur les frameworks et outils de développement web."""

    name = "Frameworks & Développement Web"
    emoji = "⚙️"
    feeds = {
        "React Blog": "https://react.dev/rss.xml",
        "Next.js Blog": "https://nextjs.org/blog/rss.xml",
        "Vue.js Blog": "https://blog.vuejs.org/feed.rss",
        "Angular Blog": "https://blog.angular.dev/feed",
        "Svelte Blog": "https://svelte.dev/blog/rss.xml",
        "Node.js Blog": "https://nodejs.org/en/feed/blog.xml",
        "Deno Blog": "https://deno.com/blog/rss.xml",
        "CSS Tricks": "https://css-tricks.com/feed/",
        "Smashing Magazine": "https://www.smashingmagazine.com/feed/",
        "Dev.to Web Dev": "https://dev.to/feed/tag/webdev",
        "JavaScript Weekly": "https://javascriptweekly.com/rss/",
        "MDN Web Docs": "https://developer.mozilla.org/en-US/blog/rss.xml",
    }
