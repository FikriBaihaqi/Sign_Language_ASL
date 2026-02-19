import os
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent
DEFAULT_DB_PATH = BASE_DIR / "app.db"


class Config:
    SECRET_KEY = os.getenv("SECRET_KEY", "dev-secret-key")
    SQLALCHEMY_DATABASE_URI = os.getenv("DATABASE_URL", f"sqlite:///{DEFAULT_DB_PATH.as_posix()}")
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    UPLOAD_FOLDER = os.getenv("UPLOAD_FOLDER", str(BASE_DIR / "storage" / "uploads"))
    RESULT_FOLDER = os.getenv("RESULT_FOLDER", str(BASE_DIR / "storage" / "results"))
    CROP_FOLDER = os.getenv("CROP_FOLDER", str(BASE_DIR / "storage" / "crop"))


def ensure_directories(config):
    upload_folder = config["UPLOAD_FOLDER"] if isinstance(config, dict) else config.UPLOAD_FOLDER
    result_folder = config["RESULT_FOLDER"] if isinstance(config, dict) else config.RESULT_FOLDER
    crop_folder = config["CROP_FOLDER"] if isinstance(config, dict) else config.CROP_FOLDER

    for folder in [upload_folder, result_folder, crop_folder]:
        os.makedirs(folder, exist_ok=True)
