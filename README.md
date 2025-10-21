# 🌍 Trip Countdown Bot for Telegram ✈️

A Telegram bot that creates daily countdowns for your upcoming travel trips! Perfect for group chats with friends to build excitement for your adventure.

## Features

- 📅 **Countdown Timer**: Automatically posts daily countdowns showing days remaining
- 📍 **Destination Tracking**: Set and track your travel destination
- 🖼️ **Daily Photos**: Beautiful, unique destination photos from Unsplash every morning
- 💡 **Interesting Facts**: AI-generated fascinating facts about your destination (powered by OpenAI)
- 👥 **Group Chat Ready**: Works perfectly in group chats with friends
- 🔄 **Smart Content**: Never repeats the same photo, generates fresh facts daily

## Daily Morning Posts Include:

1. **Days remaining** until the trip
2. **Beautiful photo** of the destination (new every day)
3. **Interesting fact** about the destination

## Prerequisites

Before you start, you'll need:

1. **Python 3.8+** installed on your system
2. **Telegram Bot Token** - Get it from [@BotFather](https://t.me/botfather) on Telegram
3. **OpenAI API Key** - Sign up at [OpenAI Platform](https://platform.openai.com/)
4. **Unsplash Access Key** - Register at [Unsplash Developers](https://unsplash.com/developers)

## Installation

### 1. Clone or Download this repository

```bash
cd "Trip countdown bot"
```

### 2. Install Python Dependencies

```bash
pip install -r requirements.txt
```

Or if you prefer using a virtual environment (recommended):

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 3. Get Your API Keys

#### Telegram Bot Token:
1. Open Telegram and search for [@BotFather](https://t.me/botfather)
2. Send `/newbot` and follow the instructions
3. Choose a name and username for your bot
4. Copy the API token you receive

#### OpenAI API Key:
1. Go to [OpenAI Platform](https://platform.openai.com/)
2. Sign up or log in
3. Navigate to API keys section
4. Create a new API key and copy it
5. Note: Usage is paid, but very cheap (a few cents per month for this use case)

#### Unsplash Access Key:
1. Go to [Unsplash Developers](https://unsplash.com/developers)
2. Sign up or log in
3. Create a new application
4. Copy your Access Key
5. Note: Free tier allows 50 requests/hour (more than enough)

### 4. Configure the Bot

Create a `.env` file in the project directory:

```bash
touch .env
```

Add your API keys to the `.env` file:

```env
TELEGRAM_BOT_TOKEN=your-telegram-bot-token-here
OPENAI_API_KEY=your-openai-api-key-here
UNSPLASH_ACCESS_KEY=your-unsplash-access-key-here
```

### 5. Optional: Configure Timezone and Post Time

Edit `config.py` to customize:

```python
# Daily post time (24-hour format)
DAILY_POST_HOUR = 9  # 9 AM
DAILY_POST_MINUTE = 0

# Timezone
TIMEZONE = 'America/New_York'  # Change to your timezone
```

Common timezone examples:
- `'America/New_York'` - Eastern Time
- `'America/Los_Angeles'` - Pacific Time
- `'Europe/London'` - UK
- `'Europe/Paris'` - Central European Time
- `'Asia/Tokyo'` - Japan
- `'Australia/Sydney'` - Sydney

## Usage

### Starting the Bot

Run the bot:

```bash
python main.py
```

Or:

```bash
python bot.py
```

The bot will start and run continuously, sending daily updates at the configured time.

**Keep the script running!** You can use:
- A server or VPS to run it 24/7
- Your computer (but keep it on)
- Cloud platforms like Heroku, AWS, Google Cloud, etc.

### Bot Commands

Add the bot to your group chat and use these commands:

#### `/start`
Shows welcome message and instructions

#### `/setdate YYYY-MM-DD`
Set your trip date

**Example:**
```
/setdate 2025-12-25
```

#### `/setdestination Your Destination`
Set your travel destination

**Example:**
```
/setdestination Paris, France
```
or
```
/setdestination Tokyo
```

#### `/info`
View current trip details and days remaining

#### `/cancel`
Cancel the current trip countdown and delete all data

### Complete Setup Example

```
User: /start
Bot: [Shows welcome message]

User: /setdate 2025-12-25
Bot: ✅ Trip date set to 2025-12-25!
     That's 65 days from now! 🎉

User: /setdestination Paris, France
Bot: ✅ Destination set to Paris, France! 🌍

User: /info
Bot: 📋 Trip Information
     📍 Destination: Paris, France
     📅 Date: 2025-12-25
     ⏳ 65 days until your trip!
```

Now every morning at 9 AM, the bot will automatically post:
- Days countdown
- Beautiful photo of Paris
- Interesting fact about Paris

## Deployment Options

### Option 1: Run on Your Computer
- Simple: just run `python main.py`
- Requires keeping your computer on 24/7

### Option 2: Deploy to a Cloud Server

**DigitalOcean / AWS / Google Cloud:**
```bash
# On your server
git clone <your-repo>
cd "Trip countdown bot"
pip install -r requirements.txt
# Add .env file with your keys
nohup python main.py &
```

**Heroku:**
1. Add a `Procfile`:
   ```
   worker: python main.py
   ```
2. Deploy using Heroku CLI or GitHub integration

### Option 3: Run with Docker

Create a `Dockerfile`:
```dockerfile
FROM python:3.9-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["python", "main.py"]
```

Run:
```bash
docker build -t trip-countdown-bot .
docker run -d --env-file .env trip-countdown-bot
```

## Troubleshooting

### Bot doesn't respond
- Make sure the bot is running (`python main.py`)
- Check that your Telegram token is correct
- Verify the bot is added to the group chat

### No images appearing
- Check your Unsplash API key is valid
- Verify you haven't exceeded the rate limit (50 requests/hour on free tier)
- Check the logs for error messages

### No facts appearing
- Verify your OpenAI API key is valid
- Check you have credits in your OpenAI account
- Look at the logs for API errors

### Wrong timezone
- Edit `TIMEZONE` in `config.py`
- Use proper timezone names from the [tz database](https://en.wikipedia.org/wiki/List_of_tz_database_time_zones)

### Daily posts not sending
- Ensure the bot script is running continuously
- Check the configured time in `config.py`
- Verify the trip has both date and destination set

## Database

The bot uses SQLite to store:
- Trip information (date and destination per chat)
- Posted images (to avoid repetition)
- Posted facts (for tracking)

Database file: `trip_countdown.db` (created automatically)

## Cost Estimates

### OpenAI API (GPT-3.5-turbo):
- ~$0.001-0.002 per fact
- For daily posts: ~$0.03-0.06 per month
- Very affordable!

### Unsplash API:
- **Free!** (50 requests/hour)
- More than enough for daily posts

### Telegram Bot:
- **Free!**

**Total estimated cost: Less than $0.10/month** 🎉

## Project Structure

```
Trip countdown bot/
├── main.py              # Entry point
├── bot.py               # Main bot logic and command handlers
├── database.py          # Database operations
├── api_clients.py       # OpenAI and Unsplash API clients
├── config.py            # Configuration
├── requirements.txt     # Python dependencies
├── .env                 # Your API keys (create this)
├── .gitignore          # Git ignore file
└── README.md           # This file
```

## Contributing

Feel free to:
- Report bugs
- Suggest features
- Submit pull requests
- Fork and customize for your needs

## License

This project is open source and available for personal use.

## Tips & Best Practices

1. **Be specific with destinations**: "Paris, France" works better than just "Paris"
2. **Test in a private chat first**: Try commands in a direct message with the bot before adding to group
3. **Set timezone correctly**: Ensure posts arrive at the right time
4. **Monitor API usage**: Check OpenAI and Unsplash dashboards occasionally
5. **Backup your database**: The `trip_countdown.db` file contains all your data

## Support

If you encounter issues:
1. Check the console logs for error messages
2. Verify all API keys are correct
3. Ensure the bot script is running
4. Check that all dependencies are installed

## Have Fun! 🎉

Enjoy counting down to your adventures! The anticipation is half the fun! 🌍✈️🏖️

---

*Made with ❤️ for travel enthusiasts*

