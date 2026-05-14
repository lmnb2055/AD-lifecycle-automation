import logging
import os
from datetime import datetime

def setup_logger() -> logging.Logger:
    os.makedirs("logs", exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    log_file = f"logs/ad_lifecycle_{timestamp}.log"

    logger = logging.getLogger("ad_lifecycle")
    logger.setLevel(logging.DEBUG)

    # files handler — record all the levels
    file_handler = logging.FileHandler(log_file, encoding='utf-8')
    file_handler.setLevel(logging.DEBUG)

    # Terminal handler — only show above info
    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.INFO)

    formatter = logging.Formatter(
        "[%(asctime)s] %(levelname)-8s %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S"
    )
    file_handler.setFormatter(formatter)
    console_handler.setFormatter(formatter)

    logger.addHandler(file_handler)
    logger.addHandler(console_handler)

    logger.info(f"Event logs start — write in {log_file}")
    return logger


if __name__ == "__main__":
    logger = setup_logger()
    logger.info("This is Info message")
    logger.warning("This is Warning message")
    logger.error("This is Errow message")
    logger.debug("This is Debug message（Only write into logs, no show in Terminal）")
    print("\n check logs/ folder, you should have a new .log file")
