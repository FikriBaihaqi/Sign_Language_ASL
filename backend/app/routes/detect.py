from flask import Blueprint, jsonify, request

from app.services.inference_service import InferenceService


detect_bp = Blueprint("detect", __name__)


@detect_bp.post("/detect")
def detect_image_api():
    image_file = request.files.get("image")
    if image_file is None:
        return jsonify({"error": "Field 'image' wajib diisi"}), 400

    upload_path = InferenceService.save_upload(image_file)
    result = InferenceService.run_detection(upload_path)

    response = {
        "uploaded_path": upload_path,
        "detected": result["detected"],
        "result_path": result["result_path"],
        "label": result["label"],
        "confidence": round(result["confidence"] * 100, 2),
        "bbox": result["bbox"],
    }
    return jsonify(response)
