import logging
import os
import json


def get_logger():
    """
    Creates and returns a reusable logger for the application.
    """

    # Load configuration
    with open("config/config.json", "r") as file:
        config = json.load(file)

    log_folder = config["log_folder"]

    # Create logs folder if it doesn't exist
    os.makedirs(log_folder, exist_ok=True)

    log_file = os.path.join(log_folder, "application.log")

    logger = logging.getLogger("BatchProcessingLogger")

    # Prevent duplicate handlers
    if logger.hasHandlers():
        return logger

    logger.setLevel(logging.INFO)

    # File Handler
    file_handler = logging.FileHandler(log_file)
    file_handler.setLevel(logging.INFO)

    # Console Handler
    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.INFO)

    # Log Format
    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)s | %(message)s",
        datefmt="%d-%m-%Y %H:%M:%S"
    )

    file_handler.setFormatter(formatter)
    console_handler.setFormatter(formatter)

    logger.addHandler(file_handler)
    logger.addHandler(console_handler)

    return logger