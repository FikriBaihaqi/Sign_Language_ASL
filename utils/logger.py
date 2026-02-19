import logging
from config import LOG_FOLDER
import os

log_file = os.path.join(LOG_FOLDER, "app.log")

logging.basicConfig(
    filename=log_file,
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger()
