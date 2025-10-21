# Deployment Guide - Run Your Bot 24/7 for FREE! 🚀

## Option 1: Render.com (Easiest, Recommended)

### Step 1: Create GitHub Repository

```bash
# Initialize git (if not already done)
git init
git add .
git commit -m "Initial commit - Trip Countdown Bot"

# Create repo on GitHub and push
git remote add origin https://github.com/YOUR_USERNAME/trip-countdown-bot.git
git branch -M main
git push -u origin main
```

### Step 2: Deploy to Render

1. **Go to [render.com](https://render.com)** and sign up (free, no credit card)

2. **Click "New +"** → Select **"Web Service"**

3. **Connect GitHub:**
   - Click "Connect account" 
   - Authorize Render to access your repos
   - Select your `trip-countdown-bot` repository

4. **Configure Service:**
   - **Name:** trip-countdown-bot
   - **Region:** Choose closest to you
   - **Branch:** main
   - **Runtime:** Python 3
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `python main.py`
   - **Plan:** Free

5. **Add Environment Variables:**
   Click "Advanced" → "Add Environment Variable"
   
   Add these three:
   ```
   TELEGRAM_BOT_TOKEN = your-token-here
   OPENAI_API_KEY = your-key-here
   UNSPLASH_ACCESS_KEY = your-key-here
   ```

6. **Click "Create Web Service"**

7. **Done!** 🎉 Your bot will be live in 2-3 minutes!

### Important Note for Render:
Since this is a bot (not a web server), Render might show "service unhealthy" but **your bot will still work fine**! The Telegram bot doesn't need to serve HTTP requests.

---

## Option 2: Railway.app

### Step 1: Create GitHub Repository (same as above)

### Step 2: Deploy to Railway

1. **Go to [railway.app](https://railway.app)** and sign up (free $5/month credits)

2. **Click "New Project"** → **"Deploy from GitHub repo"**

3. **Select your repository**

4. **Add Environment Variables:**
   - Go to "Variables" tab
   - Add:
     - `TELEGRAM_BOT_TOKEN`
     - `OPENAI_API_KEY`
     - `UNSPLASH_ACCESS_KEY`

5. **Deploy automatically starts!** 🎉

Railway is perfect for bots - it detects Python automatically and runs `python main.py`.

---

## Option 3: Fly.io (Most Powerful)

### Prerequisites:
- Install flyctl: `brew install flyctl`
- Credit card required (but won't be charged)

### Deploy:

```bash
# Login
flyctl auth signup

# Launch app (from your project directory)
flyctl launch --name trip-countdown-bot --region sjc --no-deploy

# Add secrets
flyctl secrets set TELEGRAM_BOT_TOKEN="your-token"
flyctl secrets set OPENAI_API_KEY="your-key"
flyctl secrets set UNSPLASH_ACCESS_KEY="your-key"

# Deploy
flyctl deploy

# Check status
flyctl status

# View logs
flyctl logs
```

---

## Option 4: PythonAnywhere (Simplest for Beginners)

1. **Sign up at [pythonanywhere.com](https://www.pythonanywhere.com)** (free account)

2. **Upload your files** via Files tab or Git

3. **Open a Bash console** and run:
   ```bash
   pip3.11 install -r requirements.txt --user
   ```

4. **Create a file `.env`** with your API keys

5. **Run bot in "Always-on task"** (requires paid account) OR use scheduled task

**Note:** Free tier doesn't support always-on tasks, but you can use scheduled tasks to restart it.

---

## Option 5: Oracle Cloud (Advanced - Truly Free Forever)

Oracle offers "Always Free" tier with actual VMs:

1. **Sign up at [oracle.com/cloud/free](https://www.oracle.com/cloud/free/)**
2. **Create a VM** (ARM-based instances are free forever)
3. **SSH into the server:**
   ```bash
   ssh ubuntu@your-server-ip
   ```
4. **Install Python and dependencies:**
   ```bash
   sudo apt update
   sudo apt install python3.11 python3.11-venv
   git clone your-repo
   cd trip-countdown-bot
   python3.11 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```
5. **Create `.env` file** with your keys
6. **Run with systemd** (to keep it running):
   ```bash
   sudo nano /etc/systemd/system/trip-countdown-bot.service
   ```
   
   Add:
   ```ini
   [Unit]
   Description=Trip Countdown Telegram Bot
   After=network.target

   [Service]
   Type=simple
   User=ubuntu
   WorkingDirectory=/home/ubuntu/trip-countdown-bot
   Environment="PATH=/home/ubuntu/trip-countdown-bot/venv/bin"
   ExecStart=/home/ubuntu/trip-countdown-bot/venv/bin/python main.py
   Restart=always

   [Install]
   WantedBy=multi-user.target
   ```
   
   Enable and start:
   ```bash
   sudo systemctl enable trip-countdown-bot
   sudo systemctl start trip-countdown-bot
   sudo systemctl status trip-countdown-bot
   ```

---

## 🏆 Recommendation

**For beginners:** Use **Render.com** or **Railway.app**  
**For developers:** Use **Fly.io**  
**For long-term (truly free forever):** Use **Oracle Cloud**

---

## Troubleshooting

### Bot stops responding:
- Check logs on your platform
- Verify environment variables are set
- Make sure API keys are valid

### How to view logs:
- **Render:** Click on your service → "Logs" tab
- **Railway:** Click on deployment → "Logs" tab
- **Fly.io:** Run `flyctl logs`

### How to update bot:
1. Push changes to GitHub: `git push`
2. Platform auto-deploys (Render/Railway) or run `flyctl deploy` (Fly.io)

---

## Monitoring Your Bot

After deployment, test with:
1. `/start` - Check if bot responds
2. `/setdate 2025-12-25`
3. `/setdestination Paris`
4. `/test` - Test the countdown post

Your bot is now running 24/7! 🎉

