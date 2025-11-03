from apscheduler.schedulers.blocking import BlockingScheduler
from .main import run_from_config
from .logger_setup import setup_logger
import os

logger = setup_logger()

def start_scheduler(config_path: str = "config.json", hour: int = 13, minute: int = 0):
    scheduler = BlockingScheduler()
    scheduler.add_job(lambda: run_from_config(config_path), "cron", hour=hour, minute=minute, timezone=os.getenv("TZ", None))
    logger.info("Scheduler iniciado: job diário às %02d:%02d", hour, minute)
    try:
        scheduler.start()
    except (KeyboardInterrupt, SystemExit):
        logger.info("Scheduler finalizado")

if __name__ == "__main__":
    start_scheduler()
