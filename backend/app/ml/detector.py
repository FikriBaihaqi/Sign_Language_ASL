from pathlib import Path

import cv2
from ultralytics import YOLO


BACKEND_DIR = Path(__file__).resolve().parents[2]
MODEL_PATH = BACKEND_DIR / "model" / "best.pt"

model = YOLO(str(MODEL_PATH))


def detect_image(image_path: str):
    results = model(image_path)
    result = results[0]

    save_path = image_path.replace("uploads", "results")
    annotated = result.plot()
    cv2.imwrite(save_path, annotated)

    if result.boxes is None or len(result.boxes) == 0:
        return {
            "detected": False,
            "result_path": save_path,
        }

    box = result.boxes[0]
    x1, y1, x2, y2 = map(int, box.xyxy[0].tolist())

    return {
        "detected": True,
        "result_path": save_path,
        "bbox": (x1, y1, x2, y2),
        "confidence": float(box.conf[0]),
    }
