import os
import ccxt
import json
import pandas as pd
import pandas_ta as ta
import numpy as np
from datetime import datetime, timezone
import time
import requests
from dotenv import load_dotenv
import logging

import sys

# Agregar el directorio raíz del proyecto al path
project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, project_root)

from config.config import SYMBOL, TIMEFRAME, NUM_BARS, RSI_PERIOD, BB_PERIOD, BB_STD


# Configurar logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('trading_bot.log'),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger(__name__)

# Obtener la ruta del directorio raíz del proyecto

"""
Explicación:
1. __file__ → ruta completa de trading_bot.py (ej: /ruta/crypto-trading-bot/src/trading_bot.py)
2. os.path.abspath(__file__) → asegura ruta absoluta
3. os.path.dirname() una vez → obtiene carpeta 'src' 
4. os.path.dirname() segunda vez → obtiene carpeta raíz 'crypto-trading-bot'
"""

# Cargar el archivo .env desde la raíz del proyecto
env_path = os.path.join(project_root, '.env')

load_dotenv(env_path)

# Configuración
BOT_TOKEN = os.getenv('TELEGRAM_BOT_TOKEN')
CHAT_ID = os.getenv('CHAT_ID')

class TradingBot:
    def __init__(self):
        self.exchange = ccxt.kucoin({
            'enableRateLimit': True,
            'sandbox': False  # Cambiar a True para testing
        })
        self.symbol = SYMBOL
        self.bot_token = BOT_TOKEN
        self.chat_id = CHAT_ID
        
    def send_telegram_message(self, message):
        """Envía mensaje a través de Telegram Bot"""
        if not self.bot_token or not self.chat_id:
            logger.error("Token o Chat ID de Telegram no configurados")
            return None
            
        url = f'https://api.telegram.org/bot{self.bot_token}/sendMessage'
        payload = {
            'chat_id': self.chat_id,
            'text': message,
            'parse_mode': 'Markdown'
        }
        
        try:
            response = requests.post(url, data=payload, timeout=10)
            response.raise_for_status()
            logger.info("Mensaje enviado exitosamente a Telegram")
            return response
        except requests.exceptions.RequestException as e:
            logger.error(f"Error enviando mensaje a Telegram: {e}")
            return None
    
    def fetch_market_data(self):
        """Obtiene datos del mercado"""
        try:
            symbol_for_api = self.symbol.replace('USDTM', '/USDT')
            bars = self.exchange.fetch_ohlcv(
                symbol_for_api, 
                timeframe=TIMEFRAME, 
                limit=NUM_BARS
            )
            
            df = pd.DataFrame(bars, columns=[
                'timestamp', 'open', 'high', 'low', 'close', 'volume'
            ])
            df['timestamp'] = pd.to_datetime(df['timestamp'], unit='ms')
            
            return df['close']
            
        except Exception as e:
            logger.error(f"Error obteniendo datos del mercado: {e}")
            raise
    
    def calculate_indicators(self, close_prices):
        """Calcula indicadores técnicos"""
        try:
            # Bandas de Bollinger
            bollinger_bands = ta.bbands(
                close_prices, 
                length=BB_PERIOD, 
                std=BB_STD
            )
            
            # RSI
            rsi = ta.rsi(close_prices, length=RSI_PERIOD)
            
            return bollinger_bands, rsi
            
        except Exception as e:
            logger.error(f"Error calculando indicadores: {e}")
            raise
    
    def generate_signal(self, close_price, rsi_value, lower_band, upper_band):
        """Genera señal de trading basada en los indicadores"""
        if rsi_value > 70 and close_price > upper_band:
            return "SELL", "Señal de Venta detectada"
        elif rsi_value < 30 and close_price < lower_band:
            return "BUY", "Señal de Compra detectada"
        else:
            return "HOLD", "Sin señal clara"
    
    def run(self):
        """Ejecuta el ciclo principal del bot"""
        logger.info("Iniciando Crypto Trading Bot...")
        
        while True:
            try:
                # Obtener datos del mercado
                close_prices = self.fetch_market_data()
                
                # Calcular indicadores
                bollinger_bands, rsi = self.calculate_indicators(close_prices)
                
                # Obtener valores actuales (penúltimo para evitar retraso)
                current_close = close_prices.iloc[-2]
                current_rsi = rsi.iloc[-2]
                lower_band = bollinger_bands.iloc[-2, 0]
                upper_band = bollinger_bands.iloc[-2, 2]
                
                # Log de valores actuales
                logger.info(f"Precio: {current_close:.2f}, RSI: {current_rsi:.2f}")
                logger.info(f"Banda Inferior: {lower_band:.2f}, Banda Superior: {upper_band:.2f}")
                
                # Generar señal
                signal, message = self.generate_signal(
                    current_close, current_rsi, lower_band, upper_band
                )
                
                # Enviar señal si no es HOLD
                if signal != "HOLD":
                    full_message = (
                        f"🚨 *SEÑAL DE TRADING* 🚨\n"
                        f"*Par:* {self.symbol}\n"
                        f"*Señal:* {signal}\n"
                        f"*Precio:* ${current_close:.2f}\n"
                        f"*RSI:* {current_rsi:.2f}\n"
                        f"*Razón:* {message}"
                    )
                    self.send_telegram_message(full_message)
                else:
                    logger.info("Sin señal de trading en este momento")
                    self.send_telegram_message("Sin señal de trading en este momento")
                
                # Esperar antes de la siguiente iteración
                time.sleep(300)  # 5 minutos
                
            except KeyboardInterrupt:
                logger.info("Bot detenido por el usuario")
                break
            except Exception as e:
                logger.error(f"Error en el ciclo principal: {e}")
                logger.info("Reintentando en 5 minutos...")
                time.sleep(300)

def main():
    """Función principal"""
    bot = TradingBot()
    bot.run()

if __name__ == "__main__":
    main()