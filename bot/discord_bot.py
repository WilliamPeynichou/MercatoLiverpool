"""Bot Discord principal pour la veille technologique."""

import logging

import discord
from discord.ext import commands

from bot.config import DISCORD_CHANNEL_ID, DISCORD_TOKEN
from bot.messenger import send_long_message
from bot.report import generate_report
from bot.scheduler import create_scheduler, get_cron_trigger

logger = logging.getLogger(__name__)


class VeilleBot(commands.Bot):
    """Bot Discord de veille technologique."""

    def __init__(self) -> None:
        intents = discord.Intents.default()
        intents.message_content = True
        super().__init__(command_prefix="!", intents=intents)
        self.scheduler = create_scheduler()

    async def setup_hook(self) -> None:
        """Called when the bot is starting up."""
        self.scheduler.add_job(
            self._send_scheduled_report,
            trigger=get_cron_trigger(),
            id="weekly_report",
            name="Rapport de veille hebdomadaire",
            replace_existing=True,
        )
        self.scheduler.start()
        logger.info("Scheduler started — weekly report job registered.")

    async def on_ready(self) -> None:
        """Called when the bot is connected and ready."""
        logger.info("Bot connected as %s (ID: %s)", self.user, self.user.id)
        logger.info("Monitoring channel: %s", DISCORD_CHANNEL_ID)

        channel = self.get_channel(DISCORD_CHANNEL_ID)
        if channel:
            logger.info("Channel found: #%s", channel.name)
        else:
            logger.warning(
                "Channel %s not found! Make sure the bot has access.", DISCORD_CHANNEL_ID
            )

    async def _send_scheduled_report(self) -> None:
        """Generate and send the weekly report (called by scheduler)."""
        logger.info("Generating scheduled weekly report...")
        channel = self.get_channel(DISCORD_CHANNEL_ID)

        if not channel:
            logger.error("Cannot send report: channel %s not found!", DISCORD_CHANNEL_ID)
            return

        try:
            report = await generate_report()
            await send_long_message(channel, report)
            logger.info("Weekly report sent successfully.")
        except Exception:
            logger.exception("Failed to send weekly report")

    async def send_report_now(self, channel: discord.TextChannel) -> None:
        """Generate and send a report immediately to the given channel."""
        async with channel.typing():
            report = await generate_report()
        await send_long_message(channel, report)


def create_bot() -> VeilleBot:
    """Create the bot and register commands."""
    bot = VeilleBot()

    @bot.command(name="veille")
    async def cmd_veille(ctx: commands.Context) -> None:
        """Déclencher un rapport de veille immédiat."""
        await ctx.send("🔄 Génération du rapport de veille en cours...")
        try:
            await bot.send_report_now(ctx.channel)
        except Exception as e:
            await ctx.send(f"❌ Erreur lors de la génération du rapport: {e}")
            logger.exception("Error in !veille command")

    @bot.command(name="status")
    async def cmd_status(ctx: commands.Context) -> None:
        """Afficher le statut du bot et du prochain rapport."""
        jobs = bot.scheduler.get_jobs()
        if jobs:
            next_run = jobs[0].next_run_time
            await ctx.send(
                f"✅ Bot actif\n"
                f"📅 Prochain rapport: **{next_run.strftime('%A %d/%m/%Y à %H:%M')}**\n"
                f"📡 Canal de veille: <#{DISCORD_CHANNEL_ID}>"
            )
        else:
            await ctx.send("⚠️ Aucun rapport planifié.")

    @bot.command(name="aide")
    async def cmd_aide(ctx: commands.Context) -> None:
        """Afficher l'aide du bot."""
        help_text = (
            "# 🤖 Bot de Veille Technologique\n\n"
            "Je collecte et synthétise l'actualité tech pour vous !\n\n"
            "## 📝 Commandes disponibles\n\n"
            "**!veille** → Générer un rapport de veille immédiat\n"
            "**!status** → Voir le statut et le prochain rapport automatique\n"
            "**!aide** → Afficher cette aide\n\n"
            "## 📰 Catégories surveillées\n\n"
            "🤖 **Intelligence Artificielle** — Dernières innovations IA\n"
            "⚙️ **Frameworks & Dev Web** — Outils et technologies web\n"
            "🔒 **Sécurité Web** — Vulnérabilités et bonnes pratiques\n"
            "💼 **Emploi Web France** — Tendances du marché tech\n\n"
            "## ⏰ Planification\n\n"
            "📅 Rapport automatique chaque **lundi à 11h00** (heure de Paris)\n"
            "📊 Top 5 articles par catégorie pour une lecture digeste\n"
            "🎯 Synthèses en français, claires et concises\n\n"
            "_Bon veillage ! 👀_"
        )
        await ctx.send(help_text)

    return bot


def run_bot() -> None:
    """Run the Discord bot."""
    if not DISCORD_TOKEN:
        raise RuntimeError(
            "DISCORD_TOKEN is not set! "
            "Create a .env file from .env.example and set your token."
        )

    bot = create_bot()
    bot.run(DISCORD_TOKEN, log_handler=None)
