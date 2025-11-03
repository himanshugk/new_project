from loguru import logger
import sys
from pathlib import Path

# Log folder setup
LOG_DIR = Path(__file__).resolve().parent.parent / "logs"
LOG_DIR.mkdir(parents=True, exist_ok=True)

logger.remove()
logger.add(sys.stdout, colorize=True, format="<green>{time:YYYY-MM-DD HH:mm:ss}</green> | <level>{level}</level> | {message}")
logger.add(LOG_DIR / "app.log", rotation="10 MB", retention="7 days", level="INFO")

def get_logger():
    return logger
