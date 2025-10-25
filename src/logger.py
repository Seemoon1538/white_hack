import logging
import datetime

class Logger:
    def __init__(self, log_file):
        logging.basicConfig(
            filename=log_file,
            level=logging.INFO,
            format="%(asctime)s - %(levelname)s - %(message)s"
        )
    
    def log_info(self, message):
        logging.info(message)
    
    def log_error(self, message):
        logging.error(message)