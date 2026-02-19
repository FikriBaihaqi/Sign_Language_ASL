from datetime import datetime

from .extensions import db


class GestureSession(db.Model):
    __tablename__ = "gesture_sessions"

    id = db.Column(db.Integer, primary_key=True)
    session_name = db.Column(db.String(255), nullable=False)
    status = db.Column(db.String(50), default="recording")
    total_frames = db.Column(db.Integer, default=0)
    start_time = db.Column(db.DateTime, default=datetime.utcnow)
    end_time = db.Column(db.DateTime, nullable=True)

    gestures = db.relationship("GestureRecord", backref="session", lazy=True, cascade="all, delete-orphan")

    def to_dict(self):
        return {
            "id": self.id,
            "session_name": self.session_name,
            "status": self.status,
            "total_frames": self.total_frames,
            "start_time": self.start_time.isoformat(),
            "end_time": self.end_time.isoformat() if self.end_time else None,
            "total_gestures": len(self.gestures),
        }


class GestureRecord(db.Model):
    __tablename__ = "gesture_records"

    id = db.Column(db.Integer, primary_key=True)
    session_id = db.Column(db.Integer, db.ForeignKey("gesture_sessions.id"), nullable=False)

    gesture_label = db.Column(db.String(255), nullable=False)
    confidence = db.Column(db.Float, nullable=False)
    frame_number = db.Column(db.Integer, default=0)
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)
    image_path = db.Column(db.String(500), nullable=True)

    bbox_x1 = db.Column(db.Integer, nullable=True)
    bbox_y1 = db.Column(db.Integer, nullable=True)
    bbox_x2 = db.Column(db.Integer, nullable=True)
    bbox_y2 = db.Column(db.Integer, nullable=True)

    frame_width = db.Column(db.Integer, nullable=True)
    frame_height = db.Column(db.Integer, nullable=True)

    def to_dict(self):
        return {
            "id": self.id,
            "session_id": self.session_id,
            "gesture_label": self.gesture_label,
            "confidence": round(self.confidence * 100, 2),
            "frame_number": self.frame_number,
            "timestamp": self.timestamp.isoformat(),
            "image_path": self.image_path,
            "bbox": {
                "x1": self.bbox_x1,
                "y1": self.bbox_y1,
                "x2": self.bbox_x2,
                "y2": self.bbox_y2,
            },
        }
