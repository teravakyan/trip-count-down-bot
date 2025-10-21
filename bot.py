"""
Main Telegram bot module
"""

import logging
from datetime import datetime, timedelta
from io import BytesIO
import pytz
from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    ContextTypes,
    MessageHandler,
    filters
)

from database import Database
from api_clients import OpenAIClient, UnsplashClient
import config

# Configure logging
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)


class TripCountdownBot:
    def __init__(self):
        self.db = Database(config.DATABASE_PATH)
        self.openai_client = OpenAIClient(config.OPENAI_API_KEY)
        self.unsplash_client = UnsplashClient(config.UNSPLASH_ACCESS_KEY)
        self.timezone = pytz.timezone(config.TIMEZONE)
    
    async def start_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Handle /start command"""
        welcome_message = """
🌍 *Welcome to Trip Countdown Bot!* ✈️

I'll help you count down the days until your exciting trip!

*Commands:*
📅 /setdate YYYY-MM-DD - Set your trip date
📍 /setdestination Your Destination - Set your destination
ℹ️ /info - View your current trip details
🧪 /test - Test the countdown post immediately
🗑️ /cancel - Cancel the current trip countdown

*How it works:*
1. Set your trip date with /setdate
2. Set your destination with /setdestination
3. I'll post a daily countdown every morning at 9 AM with:
   • Days remaining
   • Beautiful destination photo
   • Interesting fact about your destination

*Example:*
/setdate 2025-12-25
/setdestination Paris, France

Let's start planning your adventure! 🎉
"""
        await update.message.reply_text(welcome_message, parse_mode='Markdown')
    
    async def setdate_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Handle /setdate command"""
        chat_id = update.effective_chat.id
        
        if not context.args:
            await update.message.reply_text(
                "❌ Please provide a date in YYYY-MM-DD format.\n\n"
                "Example: /setdate 2025-12-25"
            )
            return
        
        date_str = context.args[0]
        
        # Validate date format
        try:
            trip_date = datetime.strptime(date_str, '%Y-%m-%d')
            
            # Check if date is in the future
            if trip_date.date() < datetime.now().date():
                await update.message.reply_text(
                    "❌ The trip date must be in the future!"
                )
                return
            
            # Save to database
            self.db.set_trip(chat_id, trip_date=date_str)
            
            days_left = (trip_date.date() - datetime.now().date()).days
            
            await update.message.reply_text(
                f"✅ Trip date set to *{date_str}*!\n\n"
                f"That's *{days_left} days* from now! 🎉\n\n"
                f"Don't forget to set your destination with /setdestination",
                parse_mode='Markdown'
            )
            
        except ValueError:
            await update.message.reply_text(
                "❌ Invalid date format. Please use YYYY-MM-DD format.\n\n"
                "Example: /setdate 2025-12-25"
            )
    
    async def setdestination_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Handle /setdestination command"""
        chat_id = update.effective_chat.id
        
        if not context.args:
            await update.message.reply_text(
                "❌ Please provide a destination.\n\n"
                "Example: /setdestination Paris, France"
            )
            return
        
        destination = ' '.join(context.args)
        
        # Save to database
        self.db.set_trip(chat_id, destination=destination)
        
        await update.message.reply_text(
            f"✅ Destination set to *{destination}*! 🌍\n\n"
            f"Make sure you've also set your trip date with /setdate",
            parse_mode='Markdown'
        )
    
    async def info_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Handle /info command"""
        chat_id = update.effective_chat.id
        
        trip = self.db.get_trip(chat_id)
        
        if not trip:
            await update.message.reply_text(
                "ℹ️ No trip configured yet.\n\n"
                "Use /setdate and /setdestination to set up your trip!"
            )
            return
        
        destination = trip['destination']
        trip_date_str = trip['trip_date']
        
        if not destination or not trip_date_str:
            missing = []
            if not destination:
                missing.append("destination (/setdestination)")
            if not trip_date_str:
                missing.append("date (/setdate)")
            
            await update.message.reply_text(
                f"⚠️ Trip partially configured.\n\n"
                f"Missing: {', '.join(missing)}"
            )
            return
        
        try:
            trip_date = datetime.strptime(trip_date_str, '%Y-%m-%d')
            days_left = (trip_date.date() - datetime.now().date()).days
            
            if days_left < 0:
                status = "🎊 Your trip has started! Have an amazing time!"
            elif days_left == 0:
                status = "🎉 Your trip is TODAY! Bon voyage!"
            else:
                status = f"⏳ *{days_left} days* until your trip!"
            
            await update.message.reply_text(
                f"📋 *Trip Information*\n\n"
                f"📍 Destination: *{destination}*\n"
                f"📅 Date: *{trip_date_str}*\n\n"
                f"{status}",
                parse_mode='Markdown'
            )
            
        except ValueError:
            await update.message.reply_text("❌ Error reading trip date.")
    
    async def cancel_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Handle /cancel command"""
        chat_id = update.effective_chat.id
        
        trip = self.db.get_trip(chat_id)
        
        if not trip:
            await update.message.reply_text("ℹ️ No trip configured to cancel.")
            return
        
        self.db.delete_trip(chat_id)
        await update.message.reply_text(
            "✅ Trip countdown cancelled. All data has been deleted.\n\n"
            "You can set up a new trip anytime with /setdate and /setdestination!"
        )
    
    async def test_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Handle /test command - manually trigger countdown post for testing"""
        chat_id = update.effective_chat.id
        
        trip = self.db.get_trip(chat_id)
        
        if not trip:
            await update.message.reply_text(
                "⚠️ No trip configured yet.\n\n"
                "Use /setdate and /setdestination first!"
            )
            return
        
        destination = trip['destination']
        trip_date_str = trip['trip_date']
        
        if not destination or not trip_date_str:
            missing = []
            if not destination:
                missing.append("destination (/setdestination)")
            if not trip_date_str:
                missing.append("date (/setdate)")
            
            await update.message.reply_text(
                f"⚠️ Trip partially configured.\n\n"
                f"Missing: {', '.join(missing)}"
            )
            return
        
        await update.message.reply_text("🧪 Testing countdown post... Please wait a moment...")
        
        try:
            await self._send_countdown_for_trip(context, trip)
            logger.info(f"Test command executed successfully for chat {chat_id}")
        except Exception as e:
            await update.message.reply_text(f"❌ Error during test: {str(e)}")
            logger.error(f"Test command error: {e}")
    
    async def send_daily_countdown(self, context: ContextTypes.DEFAULT_TYPE):
        """Send daily countdown message to all configured chats"""
        logger.info("Running daily countdown task")
        
        trips = self.db.get_all_trips()
        
        for trip in trips:
            try:
                await self._send_countdown_for_trip(context, trip)
            except Exception as e:
                logger.error(f"Error sending countdown for chat {trip['chat_id']}: {e}")
    
    async def _send_countdown_for_trip(self, context: ContextTypes.DEFAULT_TYPE, trip: dict):
        """Send countdown message for a specific trip"""
        chat_id = trip['chat_id']
        destination = trip['destination']
        trip_date_str = trip['trip_date']
        
        # Validate trip has all required info
        if not destination or not trip_date_str:
            logger.warning(f"Trip {chat_id} missing required info, skipping")
            return
        
        try:
            trip_date = datetime.strptime(trip_date_str, '%Y-%m-%d')
            days_left = (trip_date.date() - datetime.now().date()).days
            
            # If trip date has passed, don't send countdown
            if days_left < 0:
                logger.info(f"Trip {chat_id} date has passed, skipping")
                return
            
            # Generate countdown message
            if days_left == 0:
                countdown_text = "🎉 *TODAY IS THE DAY!* 🎉\n\nYour trip to *{}* starts today! Have an amazing adventure!"
            elif days_left == 1:
                countdown_text = "⏰ *TOMORROW!* ⏰\n\nOnly *1 day* left until your trip to *{}*! Time to pack! 🧳"
            else:
                countdown_text = "⏳ *Trip Countdown* ⏳\n\n*{} days* left until your trip to *{}*!"
            
            countdown_text = countdown_text.format(days_left if days_left > 1 else "", destination)
            
            # Fetch destination image
            used_image_ids = self.db.get_posted_image_ids(chat_id)
            image_data = self.unsplash_client.get_destination_image(destination, used_image_ids)
            
            # Generate fact
            fact = self.openai_client.generate_destination_fact(destination)
            
            # Build message
            if fact:
                countdown_text += f"\n\n💡 *Did you know?*\n{fact}"
            
            # Send message with image
            if image_data:
                try:
                    image_bytes = self.unsplash_client.download_image(image_data['url'])
                    if image_bytes:
                        caption = countdown_text + f"\n\n📸 Photo by {image_data['photographer']} on Unsplash"
                        
                        await context.bot.send_photo(
                            chat_id=chat_id,
                            photo=BytesIO(image_bytes),
                            caption=caption,
                            parse_mode='Markdown'
                        )
                        
                        # Record posted image
                        self.db.add_posted_image(chat_id, image_data['id'], image_data['url'])
                    else:
                        # Fallback to text only
                        await context.bot.send_message(chat_id=chat_id, text=countdown_text, parse_mode='Markdown')
                except Exception as e:
                    logger.error(f"Error sending image: {e}")
                    await context.bot.send_message(chat_id=chat_id, text=countdown_text, parse_mode='Markdown')
            else:
                # Fallback to text only
                await context.bot.send_message(chat_id=chat_id, text=countdown_text, parse_mode='Markdown')
            
            # Record posted fact
            if fact:
                self.db.add_posted_fact(chat_id, fact)
            
            logger.info(f"Daily countdown sent to chat {chat_id}")
            
        except ValueError:
            logger.error(f"Invalid date format for chat {chat_id}")
    
    def run(self):
        """Start the bot"""
        logger.info("Starting Trip Countdown Bot...")
        
        # Create application
        application = Application.builder().token(config.TELEGRAM_BOT_TOKEN).build()
        
        # Add command handlers
        application.add_handler(CommandHandler("start", self.start_command))
        application.add_handler(CommandHandler("setdate", self.setdate_command))
        application.add_handler(CommandHandler("setdestination", self.setdestination_command))
        application.add_handler(CommandHandler("info", self.info_command))
        application.add_handler(CommandHandler("cancel", self.cancel_command))
        application.add_handler(CommandHandler("test", self.test_command))
        
        # Schedule daily countdown
        job_queue = application.job_queue
        
        # Calculate time for daily post
        now = datetime.now(self.timezone)
        target_time = now.replace(
            hour=config.DAILY_POST_HOUR,
            minute=config.DAILY_POST_MINUTE,
            second=0,
            microsecond=0
        )
        
        # If target time has passed today, schedule for tomorrow
        if target_time <= now:
            target_time += timedelta(days=1)
        
        # Calculate seconds until first run
        seconds_until_first_run = (target_time - now).total_seconds()
        
        logger.info(f"Scheduling daily countdown for {target_time.strftime('%Y-%m-%d %H:%M:%S %Z')}")
        
        # Schedule daily job
        job_queue.run_daily(
            self.send_daily_countdown,
            time=target_time.time(),
            days=(0, 1, 2, 3, 4, 5, 6),  # Every day
        )
        
        logger.info("Bot is running. Press Ctrl+C to stop.")
        
        # Start the bot
        application.run_polling(allowed_updates=Update.ALL_TYPES)


if __name__ == '__main__':
    bot = TripCountdownBot()
    bot.run()

