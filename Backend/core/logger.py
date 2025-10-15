import logging
import os
from datetime import datetime

log_dir = os.path.abspath("logs")
os.makedirs(log_dir, exist_ok=True)

logger = logging.getLogger("fastapi_logger")
logger.setLevel(logging.INFO)
logger.propagate = False

if logger.hasHandlers():
    logger.handlers.clear()

def get_log_file_path():
    """Returns the correct log file path based on the current date"""
    now = datetime.now()
    log_path = os.path.join(log_dir, str(now.year), now.strftime('%B'))
    os.makedirs(log_path, exist_ok=True)
    return os.path.join(log_path, f"{now.day}.log")

def update_log_handler():
    """Dynamically updates log file before logging"""
    log_file = get_log_file_path()

    if logger.handlers:
        current_handler = logger.handlers[0]
        if isinstance(current_handler, logging.FileHandler) and current_handler.baseFilename == log_file:
            return  

    logger.handlers.clear()

    # Create a new file handler
    handler = logging.FileHandler(log_file, encoding="utf-8")
    formatter = logging.Formatter("%(asctime)s [%(levelname)s] - %(message)s")
    handler.setFormatter(formatter)

    logger.addHandler(handler)
