\# Crypto Trading Bot 🤖



Bot de trading automatizado que monitorea Bitcoin y envía señales via Telegram basadas en indicadores técnicos (RSI y Bandas de Bollinger).



\## Características ✨



\- Monitoreo en tiempo real de precios

\- Análisis con RSI y Bandas de Bollinger

\- Notificaciones via Telegram

\- Configuración flexible

\- Logging completo



\## Instalación 🚀



1\. \*\*Clonar el repositorio:\*\*

git clone https://github.com/tuusuario/crypto-trading-bot.git

cd crypto-trading-bot

2\.Instalar dependencias:

pip install -r requirements.txt

3\.Configurar variables de entorno:

cp .env.example .env
# Editar .env con tus credenciales

4\.Configurar el bot:

cp config/config.example.py config/config.py
# Ajustar parámetros según necesidad

Configuración ⚙️
Variables de entorno (.env)

TELEGRAM_BOT_TOKEN=tu_token_del_bot
CHAT_ID=tu_chat_id

Configuración del trading (config/config.py)

SYMBOL: Par de trading (ej: BTCUSDTM)

TIMEFRAME: Timeframe para análisis (5m, 15m, 1h, etc.)

RSI_PERIOD: Período para RSI

BB_PERIOD: Período para Bandas de Bollinger

Uso 🎯

py -3.13 src/trading_bot.py
Señales de Trading 📈
COMPRA: RSI < 30 y precio por debajo de la banda inferior

VENTA: RSI > 70 y precio por encima de la banda superior

Estructura del Proyecto 📁

crypto-trading-bot/
├── src/
│   └── trading_bot.py
├── config/
│   └── config.example.py
├── docs/
│   └── README.md
├── requirements.txt
├── .gitignore
├── .env.example
└── LICENSE

Advertencias ⚠️
Este bot es para propósitos educativos

Siempre prueba en entornos de simulación primero

El trading conlleva riesgos financieros

Monitorea el bot regularmente

Contribuciones 🤝
Las contribuciones son bienvenidas. Por favor:

Fork el proyecto

Crea una rama para tu feature

Commit tus cambios

Push a la rama

Abre un Pull Request

Licencia 📄
MIT License - ver LICENSE para detalles.

Environment variables
.env
.env.local
.env.production

Python
pycache/
*.py[cod]
*$py.class
*.so
.Python
build/
develop-eggs/
dist/
downloads/
eggs/
.eggs/
lib/
lib64/
parts/
sdist/
var/
wheels/
*.egg-info/
.installed.cfg
*.egg

Logs
*.log
logs/

IDE
.vscode/
.idea/
*.swp
*.swo

OS
.DS_Store
Thumbs.db

Database
*.db
*.sqlite3

Archivo .env.example

Telegram Bot Configuration
TELEGRAM_BOT_TOKEN=your_telegram_bot_token_here
CHAT_ID=your_telegram_chat_id_here

Exchange Configuration (Optional)
EXCHANGE_API_KEY=your_exchange_api_key
EXCHANGE_SECRET=your_exchange_secret

