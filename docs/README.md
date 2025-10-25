Crypto Trading Bot 🤖
Automated trading bot that monitors Bitcoin and sends signals via Telegram based on technical indicators (RSI and Bollinger Bands).

Features ✨
Real-time price monitoring

RSI and Bollinger Bands analysis

Telegram notifications

Flexible configuration

Comprehensive logging

Installation 🚀
Clone the repository:

git clone https://github.com/yourusername/crypto-trading-bot.git

cd crypto-trading-bot

Install dependencies:

pip install -r requirements.txt

Set up environment variables:

cp .env.example .env

Edit .env with your credentials

Configure the bot:

cp config/config.example.py config/config.py

Adjust parameters as needed

Configuration ⚙️ Environment Variables (.env)
TELEGRAM_BOT_TOKEN=your_bot_token
CHAT_ID=your_chat_id

Trading Configuration (config/config.py)
SYMBOL: Trading pair (e.g. BTCUSDTM)
TIMEFRAME: Timeframe for analysis (5m, 15m, 1h, etc.)
RSI_PERIOD: Period for RSI
BB_PERIOD: Period for Bollinger Bands

Usage 🎯
py -3.13 src/trading_bot.py

Trading Signals 📈 BUY: RSI < 30 and price below lower band
SELL: RSI > 70 and price above upper band

Project Structure 📁
crypto-trading-bot/
├── src/
│ └── trading_bot.py
├── config/
│ └── config.example.py
├── docs/
│ └── README.md
├── requirements.txt
├── .gitignore
├── .env.example
└── LICENSE

Warnings ⚠️ This bot is for educational purposes
Always test in simulated environments first
Trading involves financial risks
Monitor the bot regularly

Contributions 🤝 Contributions are welcome. Please:
Fork the project
Create a feature branch
Commit your changes
Push to the branch
Open a Pull Request

License 📄 MIT License - see LICENSE for details.
Environment variables .env .env.local .env.production
Python pycache/ *.py[cod] *$py.class *.so .Python build/ develop-eggs/ dist/ downloads/ eggs/ .eggs/ lib/ lib64/ parts/ sdist/ var/ wheels/ *.egg-info/ .installed.cfg *.egg
Logs *.log logs/
IDE .vscode/ .idea/ *.swp *.swo
OS .DS_Store Thumbs.db
Database *.db *.sqlite3
File .env.example
Telegram Bot Configuration
TELEGRAM_BOT_TOKEN=your_telegram_bot_token_here
CHAT_ID=your_telegram_chat_id_here

Exchange Configuration (Optional)
EXCHANGE_API_KEY=your_exchange_api_key
EXCHANGE_SECRET=your_exchange_secret