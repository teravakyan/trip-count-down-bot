"""
Configuration file for the Trip Countdown Bot
Copy this to config_local.py and fill in your API keys
"""

import os
from dotenv import load_dotenv

load_dotenv()

# Telegram Bot Token
TELEGRAM_BOT_TOKEN = os.getenv('TELEGRAM_BOT_TOKEN', 'your-telegram-bot-token-here')

# OpenAI API Key for generating facts
OPENAI_API_KEY = os.getenv('OPENAI_API_KEY', 'your-openai-api-key-here')

# Unsplash API Key for destination images
UNSPLASH_ACCESS_KEY = os.getenv('UNSPLASH_ACCESS_KEY', 'your-unsplash-access-key-here')

# Database configuration
DATABASE_PATH = 'trip_countdown.db'

# Daily post time (24-hour format)
DAILY_POST_HOUR = 9  # 9 AM
DAILY_POST_MINUTE = 0

# Timezone (change to your timezone)
TIMEZONE = 'UTC'  # e.g., 'America/New_York', 'Europe/London', 'Asia/Tokyo'

