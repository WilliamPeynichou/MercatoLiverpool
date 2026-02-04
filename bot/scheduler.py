"""Scheduler pour l'envoi automatique des rapports de veille."""

import logging
from zoneinfo import ZoneInfo

from apscheduler.schedulers.asyncio import AsyncIOScheduler
from apscheduler.triggers.cron import CronTrigger

from bot.config import SCHEDULE_DAY, SCHEDULE_HOUR, SCHEDULE_MINUTE, TIMEZONE

logger = logging.getLogger(__name__)


def create_scheduler() -> AsyncIOScheduler:
    """Create and configure the APScheduler instance."""
    tz = ZoneInfo(TIMEZONE)
    scheduler = AsyncIOScheduler(timezone=tz)

    logger.info(
        "Scheduler configured: every %s at %02d:%02d (%s)",
        SCHEDULE_DAY,
        SCHEDULE_HOUR,
        SCHEDULE_MINUTE,
        TIMEZONE,
    )

    return scheduler


def get_cron_trigger() -> CronTrigger:
    """Build the cron trigger for the weekly report."""
    return CronTrigger(
        day_of_week=SCHEDULE_DAY,
        hour=SCHEDULE_HOUR,
        minute=SCHEDULE_MINUTE,
        timezone=ZoneInfo(TIMEZONE),
    )
