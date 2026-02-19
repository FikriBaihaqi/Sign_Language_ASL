from flask import Flask, render_template, request, Response, jsonify
import os
import cv2
import json
from datetime import datetime
from config import UPLOAD_FOLDER, RESULT_FOLDER, CROP_FOLDER, SQLALCHEMY_DATABASE_URI, SQLALCHEMY_TRACK_MODIFICATIONS
from utils.pipeline import run_pipeline
from utils.database import db, GestureSession, GestureRecord
from utils.video_capture import get_video_capture, encode_frame_to_jpeg, draw_detection_on_frame
from utils.detector import detect_image
from utils.classifier import classify_image

app = Flask(__name__)

# Database configuration
app.config['SQLALCHEMY_DATABASE_URI'] = SQLALCHEMY_DATABASE_URI
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = SQLALCHEMY_TRACK_MODIFICATIONS
db.init_app(app)

# Initialize database
with app.app_context():
    db.create_all()

# Global variables untuk tracking frame count
frame_count = 0

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/realtime")
def realtime():
    """Halaman untuk real-time detection"""
    return render_template("realtime.html")

@app.route("/detect", methods=["POST"])
def detect():
    """Upload gambar untuk deteksi"""
    file = request.files["image"]
    path = os.path.join(UPLOAD_FOLDER, file.filename)
    file.save(path)

    result = run_pipeline(path)

    # ❌ Tidak terdeteksi
    if result["status"] == "no_detection":
        return render_template(
            "result.html",
            image_path="/" + result["result_path"],
            label="Tidak terdeteksi",
            confidence=0
        )

    return render_template(
        "result.html",
        image_path="/" + result["result_path"],
        label=result["label"],
        confidence=round(result["confidence"] * 100, 2)
    )

# ===== VIDEO STREAMING ENDPOINTS =====

@app.route("/video_feed")
def video_feed():
    """Endpoint untuk streaming video dari webcam"""
    def generate():
        video_capture = get_video_capture()
        video_capture.start()
        
        while video_capture.is_running:
            frame = video_capture.get_frame()
            if frame is None:
                continue
                
            # Draw detection result jika ada
            detection = video_capture.get_detection()
            if detection:
                frame = draw_detection_on_frame(frame, detection)
            
            # Encode frame to JPEG
            jpeg_data = encode_frame_to_jpeg(frame)
            if jpeg_data:
                yield (b'--frame\r\n'
                       b'Content-Type: image/jpeg\r\n'
                       b'Content-Length: ' + str(len(jpeg_data)).encode() + b'\r\n\r\n' + jpeg_data + b'\r\n')
    
    return Response(generate(),
                    mimetype='multipart/x-mixed-replace; boundary=frame')

@app.route("/start_session", methods=["POST"])
def start_session():
    """Mulai session recording baru"""
    global frame_count
    
    try:
        data = request.json or {}
        session_name = data.get('session_name', f"Session_{datetime.now().strftime('%Y%m%d_%H%M%S')}")
        
        # Create session
        new_session = GestureSession(
            session_name=session_name,
            status='recording'
        )
        db.session.add(new_session)
        db.session.commit()
        
        frame_count = 0
        
        # Start video capture
        video_capture = get_video_capture()
        video_capture.start()
        
        return jsonify({
            'success': True,
            'session_id': new_session.id,
            'message': f'Session {session_name} dimulai'
        })
    except Exception as e:
        import traceback
        traceback.print_exc()
        return jsonify({'success': False, 'error': str(e)}), 400

@app.route("/process_frame", methods=["POST"])
def process_frame():
    """Proses frame untuk deteksi gesture"""
    global frame_count
    
    session_id = request.form.get('session_id')
    if not request.files.get('frame') or not session_id:
        return jsonify({'success': False, 'error': 'No frame or session_id'}), 400
    
    try:
        # Query session dari database
        current_session = GestureSession.query.get(int(session_id))
        if not current_session:
            return jsonify({'success': False, 'error': 'Session not found'}), 400
        
        frame_file = request.files['frame']
        frame_count += 1
        
        # Save frame temporarily to uploads folder (untuk kompatibilitas dengan detector)
        filename = f'frame_{session_id}_{frame_count}.jpg'
        temp_path = os.path.join(UPLOAD_FOLDER, filename)
        frame_file.save(temp_path)
        
        # Detect gesture
        detect_result = detect_image(temp_path)
        
        if not detect_result["detected"]:
            # Clean up temp frame
            if os.path.exists(temp_path):
                os.remove(temp_path)
            return jsonify({
                'detected': False,
                'frame_number': frame_count
            })
        
        # Extract and classify
        x1, y1, x2, y2 = detect_result["bbox"]
        image = cv2.imread(temp_path)
        crop = image[y1:y2, x1:x2]
        
        # Save crop untuk database reference
        crop_filename = f'crop_{session_id}_{frame_count}.jpg'
        crop_path = os.path.join(CROP_FOLDER, crop_filename)
        cv2.imwrite(crop_path, crop)
        
        # Classify gesture
        label, confidence = classify_image(crop_path)
        
        # Save to database
        gesture_record = GestureRecord(
            session_id=int(session_id),
            gesture_label=label,
            confidence=confidence,
            frame_number=frame_count,
            image_path=crop_path,
            frame_width=image.shape[1],
            frame_height=image.shape[0],
            bbox_x1=x1,
            bbox_y1=y1,
            bbox_x2=x2,
            bbox_y2=y2
        )
        db.session.add(gesture_record)
        current_session.total_frames = frame_count
        db.session.commit()
        
        # Clean up temp frame
        if os.path.exists(temp_path):
            os.remove(temp_path)
        
        # Return result
        detection_result = {
            'detected': True,
            'label': label,
            'confidence': round(confidence * 100, 2),
            'bbox': [x1, y1, x2, y2],
            'frame_number': frame_count
        }
        
        # Update video capture with detection
        video_capture = get_video_capture()
        video_capture.set_detection(detection_result)
        
        return jsonify(detection_result)
        
    except Exception as e:
        import traceback
        traceback.print_exc()
        return jsonify({'success': False, 'error': str(e)}), 400

@app.route("/stop_session", methods=["POST"])
def stop_session():
    """Hentikan session recording"""
    try:
        data = request.json or {}
        session_id = data.get('session_id')
        
        if not session_id:
            return jsonify({'success': False, 'error': 'Missing session_id'}), 400
        
        # Query session dari database
        current_session = GestureSession.query.get(int(session_id))
        if not current_session:
            return jsonify({'success': False, 'error': 'Session not found'}), 404
        
        current_session.end_time = datetime.utcnow()
        current_session.status = 'completed'
        db.session.commit()
        
        session_data = current_session.to_dict()
        
        # Stop video capture
        video_capture = get_video_capture()
        video_capture.stop()
        
        return jsonify({
            'success': True,
            'session': session_data,
            'message': 'Session selesai'
        })
    except Exception as e:
        import traceback
        traceback.print_exc()
        return jsonify({'success': False, 'error': str(e)}), 400

@app.route("/session_history")
def session_history():
    """Ambil history session"""
    try:
        sessions = GestureSession.query.order_by(GestureSession.start_time.desc()).limit(20).all()
        return jsonify({
            'sessions': [session.to_dict() for session in sessions]
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.route("/session_details/<int:session_id>")
def session_details(session_id):
    """Ambil detail session tertentu"""
    try:
        session = GestureSession.query.get(session_id)
        if not session:
            return jsonify({'error': 'Session not found'}), 404
        
        session_data = session.to_dict()
        session_data['gestures'] = [g.to_dict() for g in session.gestures]
        
        return jsonify(session_data)
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.route("/get_current_frame")
def get_current_frame():
    """Get current frame dari video capture"""
    try:
        video_capture = get_video_capture()
        frame = video_capture.get_frame()
        
        if frame is None:
            return Response(b'No frame', status=404)
        
        jpeg_data = encode_frame_to_jpeg(frame)
        if not jpeg_data:
            return Response(b'Encode failed', status=500)
        
        return Response(jpeg_data, mimetype='image/jpeg')
    except Exception as e:
        return Response(str(e).encode(), mimetype='text/plain', status=500)

if __name__ == "__main__":
    app.run(debug=True, threaded=True)
