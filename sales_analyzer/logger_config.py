from loguru import logger

def setup_logger():
    logger.add(
        "logs/app.log",
        format="{time} | {level} | {message}",
        level="INFO",
        rotation="500 KB"
    )
    return logger