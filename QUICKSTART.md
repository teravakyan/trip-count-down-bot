# Quick Start Guide 🚀

Get your Trip Countdown Bot running in 5 minutes!

## Step 1: Get API Keys (5 minutes)

### Telegram Bot Token
1. Open Telegram and search for `@BotFather`
2. Send: `/newbot`
3. Follow instructions to name your bot
4. **Copy the token** you receive

### OpenAI API Key  
1. Visit: https://platform.openai.com/api-keys
2. Sign up/login
3. Click "Create new secret key"
4. **Copy the key** (starts with `sk-`)
5. Add $5-10 credit (enough for months of use)

### Unsplash Access Key
1. Visit: https://unsplash.com/oauth/applications
2. Sign up/login  
3. Click "New Application"
4. Accept terms and create app
5. **Copy your "Access Key"**

## Step 2: Install (1 minute)

```bash
# Install dependencies
pip install -r requirements.txt

# Create .env file
cat > .env << EOF
TELEGRAM_BOT_TOKEN=paste-your-telegram-token-here
OPENAI_API_KEY=paste-your-openai-key-here
UNSPLASH_ACCESS_KEY=paste-your-unsplash-key-here
EOF
```

## Step 3: Run (30 seconds)

```bash
python main.py
```

You should see:
```
INFO - Starting Trip Countdown Bot...
INFO - Bot is running. Press Ctrl+C to stop.
```

## Step 4: Test (2 minutes)

1. Open Telegram
2. Search for your bot (the username you created)
3. Send: `/start`
4. Send: `/setdate 2025-12-25`
5. Send: `/setdestination Tokyo, Japan`
6. Send: `/info`

## Step 5: Add to Group Chat

1. Create a group chat with friends
2. Add your bot to the group
3. The bot will automatically post every morning at 9 AM!

## Done! 🎉

Your bot is now running and will send daily countdown messages!

---

**Pro Tips:**

- Keep the terminal running (the bot needs to be online)
- To run 24/7, deploy to a cloud server (see README.md)
- Change timezone in `config.py` if needed
- Costs less than $0.10/month to run!

**Need Help?** Check the full README.md for troubleshooting and deployment options.

