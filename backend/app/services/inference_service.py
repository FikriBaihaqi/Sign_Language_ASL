import os
from pathlib import Path
from uuid import uuid4

import cv2
from flask import current_app
from werkzeug.utils import secure_filename

from app.ml.detector import detect_image
from app.ml.classifier import classify_image


class InferenceService:
    @staticmethod
    def save_upload(file_storage):
        filename = secure_filename(file_storage.filename or "upload.jpg")
        filename = f"{Path(filename).stem}_{uuid4().hex[:8]}{Path(filename).suffix or '.jpg'}"
        upload_path = os.path.join(current_app.config["UPLOAD_FOLDER"], filename)
        file_storage.save(upload_path)
        return upload_path

    @staticmethod
    def run_detection(image_path: str):
        detect_result = detect_image(image_path)
        if not detect_result.get("detected"):
            return {
                "detected": False,
                "result_path": detect_result.get("result_path"),
                "label": None,
                "confidence": 0,
                "bbox": None,
                "crop_path": None,
            }

        x1, y1, x2, y2 = detect_result["bbox"]
        image = cv2.imread(image_path)
        crop = image[y1:y2, x1:x2]

        crop_filename = f"crop_{uuid4().hex[:10]}.jpg"
        crop_path = os.path.join(current_app.config["CROP_FOLDER"], crop_filename)
        cv2.imwrite(crop_path, crop)

        label, confidence = classify_image(crop_path)

        return {
            "detected": True,
            "result_path": detect_result.get("result_path"),
            "label": label,
            "confidence": confidence,
            "bbox": [x1, y1, x2, y2],
            "crop_path": crop_path,
            "frame_width": int(image.shape[1]),
            "frame_height": int(image.shape[0]),
        }
