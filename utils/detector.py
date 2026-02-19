from ultralytics import YOLO
import cv2
import os

model = YOLO("model/best.pt")

def detect_image(image_path):
    results = model(image_path)
    result = results[0]

    save_path = image_path.replace("uploads", "results")
    annotated = result.plot()
    cv2.imwrite(save_path, annotated)

    # ❌ Tidak ada deteksi
    if result.boxes is None or len(result.boxes) == 0:
        return {
            "detected": False,
            "result_path": save_path
        }

    box = result.boxes[0]
    x1, y1, x2, y2 = map(int, box.xyxy[0].tolist())

    return {
        "detected": True,
        "result_path": save_path,
        "bbox": (x1, y1, x2, y2),
        "confidence": float(box.conf[0])
    }
