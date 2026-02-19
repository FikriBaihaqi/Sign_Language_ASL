import cv2
import os
from utils.detector import detect_image
from utils.classifier import classify_image

def run_pipeline(image_path):
    detect_result = detect_image(image_path)

    # ❌ Tidak terdeteksi
    if not detect_result["detected"]:
        return {
            "status": "no_detection",
            "result_path": detect_result["result_path"]
        }

    x1, y1, x2, y2 = detect_result["bbox"]

    image = cv2.imread(image_path)
    crop = image[y1:y2, x1:x2]

    crop_path = image_path.replace("uploads", "crop")
    os.makedirs(os.path.dirname(crop_path), exist_ok=True)
    cv2.imwrite(crop_path, crop)

    label, cls_conf = classify_image(crop_path)

    return {
        "status": "success",
        "result_path": detect_result["result_path"],
        "label": label,
        "confidence": cls_conf
    }
