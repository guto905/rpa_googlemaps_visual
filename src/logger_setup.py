from logging import getLogger, Formatter, StreamHandler, INFO, FileHandler
from logging.handlers import RotatingFileHandler
import os
import logging

def setup_logger(name: str = "rpa_gmaps", level: str = None):
    logger = getLogger(name)
    if logger.handlers:
        return logger
    level_env = level or os.getenv("LOG_LEVEL", "INFO")
    numeric_level = getattr(logging, level_env.upper(), INFO)
    logger.setLevel(numeric_level)

    fmt = Formatter("%(asctime)s [%(levelname)s] %(name)s - %(message)s")
    sh = StreamHandler()
    sh.setFormatter(fmt)
    logger.addHandler(sh)

    fh = RotatingFileHandler("rpa_gmaps.log", maxBytes=3_000_000, backupCount=5)
    fh.setFormatter(fmt)
    logger.addHandler(fh)
    return logger
