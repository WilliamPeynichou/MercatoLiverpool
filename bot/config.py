import os
from dotenv import load_dotenv

load_dotenv()

DISCORD_TOKEN = os.getenv("DISCORD_TOKEN", "")
DISCORD_CHANNEL_ID = int(os.getenv("DISCORD_CHANNEL_ID", "0"))
TIMEZONE = os.getenv("TIMEZONE", "Europe/Paris")
SCHEDULE_DAY = os.getenv("SCHEDULE_DAY", "mon")
SCHEDULE_HOUR = int(os.getenv("SCHEDULE_HOUR", "10"))
SCHEDULE_MINUTE = int(os.getenv("SCHEDULE_MINUTE", "0"))
LOOKBACK_DAYS = int(os.getenv("LOOKBACK_DAYS", "7"))

DISCORD_MAX_LENGTH = 2000
