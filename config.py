import os
from dotenv import load_dotenv
import json
load_dotenv()

class Config:
    TOKEN_DERIV = os.getenv('TOKEN_DERIV', 'fWxVwvsMPReU1Cm')
    APP_ID = os.getenv('APP_ID', '1089')
    PORCENTAJE_RIESGO = float(os.getenv('PORCENTAJE_RIESGO', 2))
    TOKEN_TELEGRAM = os.getenv('TOKEN_TELEGRAM', '8108237450:AAEVV9ggf0CFIG2V7jlBt4W5hyscKu16-Vk')
    ID_CHAT = os.getenv('ID_CHAT', '6387343639')
    MAX_PERDIDAS_CONSECUTIVAS = int(os.getenv('MAX_PERDIDAS_CONSECUTIVAS', 2))
    TIEMPO_BLOQUEO_SEGUNDOS = int(os.getenv('TIEMPO_BLOQUEO_SEGUNDOS', 1800))
    MIN_WINRATE_HISTORICO = float(os.getenv('MIN_WINRATE_HISTORICO', 0.55))
    VOLUME_SPIKE_FACTOR = float(os.getenv('VOLUME_SPIKE_FACTOR', 1.5))
    BANDWIDTH_ROUNDS = int(os.getenv('BANDWIDTH_ROUNDS', 50))
    ARCHIVO_MEMORIA = os.getenv('ARCHIVO_MEMORIA', 'registro_carlos_rango.json')
    ARCHIVO_LOG = os.getenv('ARCHIVO_LOG', 'registro_rango_log.json')
    BASE_DATOS = os.getenv('BASE_DATOS', 'bot_rango.db')
    DEBUG = os.getenv('DEBUG', 'False').lower() == 'true'
    LOG_LEVEL = os.getenv('LOG_LEVEL', 'INFO')
    BACKTESTING_ENABLED = os.getenv('BACKTESTING_ENABLED', 'False').lower() == 'true'
    ACTIVOS = json.loads(os.getenv('ACTIVOS', '[{"symbol": "R_10", "n": "Vol 10"}, {"symbol": "R_25", "n": "Vol 25"}, {"symbol": "R_50", "n": "Vol 50"}, {"symbol": "R_75", "n": "Vol 75"}, {"symbol": "R_100", "n": "Vol 100"}]'))
