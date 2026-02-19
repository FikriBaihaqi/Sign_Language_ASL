import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Folder
UPLOAD_FOLDER = os.path.join(BASE_DIR, "static/uploads")
RESULT_FOLDER = os.path.join(BASE_DIR, "static/results")
LOG_FOLDER = os.path.join(BASE_DIR, "static/logs")
CROP_FOLDER = os.path.join(BASE_DIR, "static/crop")

# Model paths
YOLO_MODEL_PATH = os.path.join(BASE_DIR, "model/best.pt")
CNN_MODEL_PATH = os.path.join(BASE_DIR, "model/resnet.pth")
CLASS_NAMES_PATH = os.path.join(BASE_DIR, "model/class_names.json")

# Image
IMG_SIZE = 224

# Database
SQLALCHEMY_DATABASE_URI = f"sqlite:///{os.path.join(BASE_DIR, 'gesture_database.db')}"
SQLALCHEMY_TRACK_MODIFICATIONS = False

# Video
VIDEO_FPS = 30
VIDEO_FRAME_SIZE = (640, 480)

# Create folders if not exist
for folder in [UPLOAD_FOLDER, RESULT_FOLDER, LOG_FOLDER, CROP_FOLDER]:
    os.makedirs(folder, exist_ok=True)
