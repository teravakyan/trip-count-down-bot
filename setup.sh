#!/bin/bash

# Setup script for Trip Countdown Bot

echo "🌍 Trip Countdown Bot Setup 🌍"
echo "================================"
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed. Please install Python 3.8 or higher."
    exit 1
fi

echo "✅ Python 3 found: $(python3 --version)"
echo ""

# Create virtual environment
echo "📦 Creating virtual environment..."
python3 -m venv venv

# Activate virtual environment
echo "🔄 Activating virtual environment..."
source venv/bin/activate

# Install requirements
echo "📥 Installing dependencies..."
pip install --upgrade pip
pip install -r requirements.txt

echo ""
echo "✅ Dependencies installed successfully!"
echo ""

# Create .env file if it doesn't exist
if [ ! -f .env ]; then
    echo "📝 Creating .env file..."
    cat > .env << 'EOF'
TELEGRAM_BOT_TOKEN=your-telegram-bot-token-here
OPENAI_API_KEY=your-openai-api-key-here
UNSPLASH_ACCESS_KEY=your-unsplash-access-key-here
EOF
    echo "✅ .env file created!"
    echo ""
    echo "⚠️  IMPORTANT: Edit the .env file and add your API keys!"
    echo ""
else
    echo "ℹ️  .env file already exists, skipping creation."
    echo ""
fi

echo "================================"
echo "🎉 Setup Complete! 🎉"
echo "================================"
echo ""
echo "Next steps:"
echo "1. Edit .env file and add your API keys"
echo "   - Telegram: Get from @BotFather on Telegram"
echo "   - OpenAI: Get from platform.openai.com"
echo "   - Unsplash: Get from unsplash.com/developers"
echo ""
echo "2. Run the bot:"
echo "   source venv/bin/activate"
echo "   python main.py"
echo ""
echo "For detailed instructions, see README.md or QUICKSTART.md"
echo ""

