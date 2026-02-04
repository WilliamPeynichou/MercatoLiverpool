from bot.collectors.base import BaseCollector


class SecurityCollector(BaseCollector):
    """Collecteur de veille sur la sécurité web."""

    name = "Sécurité Web"
    emoji = "🔒"
    feeds = {
        "The Hacker News": "https://feeds.feedburner.com/TheHackersNews",
        "Krebs on Security": "https://krebsonsecurity.com/feed/",
        "CERT-FR Alertes": "https://www.cert.ssi.gouv.fr/alerte/feed/",
        "CERT-FR Avis": "https://www.cert.ssi.gouv.fr/avis/feed/",
        "OWASP Blog": "https://owasp.org/feed.xml",
        "Bleeping Computer": "https://www.bleepingcomputer.com/feed/",
        "Dark Reading": "https://www.darkreading.com/rss.xml",
        "Security Weekly": "https://securityweekly.com/feed/",
        "Schneier on Security": "https://www.schneier.com/feed/atom/",
        "PortSwigger Research": "https://portswigger.net/research/rss",
    }
