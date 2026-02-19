from datetime import datetime

from flask import Blueprint, jsonify, request

from app.extensions import db
from app.models import GestureRecord, GestureSession
from app.services.inference_service import InferenceService


sessions_bp = Blueprint("sessions", __name__)


@sessions_bp.post("/sessions/start")
def start_session():
    payload = request.get_json(silent=True) or {}
    session_name = payload.get("session_name") or f"Session_{datetime.utcnow().strftime('%Y%m%d_%H%M%S')}"

    session = GestureSession(session_name=session_name, status="recording")
    db.session.add(session)
    db.session.commit()

    return jsonify({"success": True, "session": session.to_dict()})


@sessions_bp.post("/sessions/process-frame")
def process_frame():
    image_file = request.files.get("image")
    session_id = request.form.get("session_id", type=int)
    frame_number = request.form.get("frame_number", type=int, default=0)

    if not image_file or not session_id:
        return jsonify({"error": "Field 'image' dan 'session_id' wajib diisi"}), 400

    session = GestureSession.query.get(session_id)
    if not session:
        return jsonify({"error": "Session tidak ditemukan"}), 404

    upload_path = InferenceService.save_upload(image_file)
    result = InferenceService.run_detection(upload_path)

    if result["detected"]:
        x1, y1, x2, y2 = result["bbox"]
        record = GestureRecord(
            session_id=session.id,
            gesture_label=result["label"],
            confidence=result["confidence"],
            frame_number=frame_number,
            image_path=result["crop_path"],
            bbox_x1=x1,
            bbox_y1=y1,
            bbox_x2=x2,
            bbox_y2=y2,
            frame_width=result["frame_width"],
            frame_height=result["frame_height"],
        )
        db.session.add(record)

    session.total_frames = max(session.total_frames, frame_number)
    db.session.commit()

    return jsonify({
        "success": True,
        "detected": result["detected"],
        "label": result["label"],
        "confidence": round(result["confidence"] * 100, 2),
        "bbox": result["bbox"],
    })


@sessions_bp.post("/sessions/stop")
def stop_session():
    payload = request.get_json(silent=True) or {}
    session_id = payload.get("session_id")
    if not session_id:
        return jsonify({"error": "Field 'session_id' wajib diisi"}), 400

    session = GestureSession.query.get(session_id)
    if not session:
        return jsonify({"error": "Session tidak ditemukan"}), 404

    session.status = "completed"
    session.end_time = datetime.utcnow()
    db.session.commit()

    return jsonify({"success": True, "session": session.to_dict()})


@sessions_bp.get("/sessions")
def list_sessions():
    sessions = GestureSession.query.order_by(GestureSession.start_time.desc()).limit(50).all()
    return jsonify({"sessions": [session.to_dict() for session in sessions]})


@sessions_bp.get("/sessions/<int:session_id>")
def session_detail(session_id: int):
    session = GestureSession.query.get(session_id)
    if not session:
        return jsonify({"error": "Session tidak ditemukan"}), 404

    return jsonify({
        **session.to_dict(),
        "gestures": [record.to_dict() for record in session.gestures],
    })
