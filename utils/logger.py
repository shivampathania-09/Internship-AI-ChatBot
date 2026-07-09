import logging
import os
from config.settings import SETTINGS

def get_logger(name):
    """
    Sets up a standardized logger for the application.
    """
    logger = logging.getLogger(name)
    
    # Only configure if no handlers are present
    if not logger.handlers:
        log_level_str = SETTINGS.get('logging', {}).get('level', 'INFO').upper()
        log_level = getattr(logging, log_level_str, logging.INFO)
        logger.setLevel(log_level)

        # Create formatters
        formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')

        # Console handler
        ch = logging.StreamHandler()
        ch.setFormatter(formatter)
        logger.addHandler(ch)

        # File handler (fallback to logs/chatbot.log if not in config)
        log_file = SETTINGS.get('logging', {}).get('file', 'logs/chatbot.log')
        if log_file:
            # Ensure directory exists
            os.makedirs(os.path.dirname(log_file), exist_ok=True)
            fh = logging.FileHandler(log_file)
            fh.setFormatter(formatter)
            logger.addHandler(fh)

    return logger
