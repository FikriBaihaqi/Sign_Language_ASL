from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
import json

db = SQLAlchemy()

class GestureSession(db.Model):
    """Model untuk menyimpan session rekaman gerakan"""
    __tablename__ = 'gesture_sessions'
    
    id = db.Column(db.Integer, primary_key=True)
    session_name = db.Column(db.String(255), nullable=False)
    start_time = db.Column(db.DateTime, default=datetime.utcnow)
    end_time = db.Column(db.DateTime)
    total_frames = db.Column(db.Integer, default=0)
    status = db.Column(db.String(50), default='recording')  # recording, completed, stopped
    
    # Relationship
    gestures = db.relationship('GestureRecord', backref='session', lazy=True, cascade='all, delete-orphan')
    
    def to_dict(self):
        return {
            'id': self.id,
            'session_name': self.session_name,
            'start_time': self.start_time.isoformat(),
            'end_time': self.end_time.isoformat() if self.end_time else None,
            'total_frames': self.total_frames,
            'status': self.status,
            'total_gestures': len(self.gestures)
        }

class GestureRecord(db.Model):
    """Model untuk menyimpan setiap deteksi gerakan"""
    __tablename__ = 'gesture_records'
    
    id = db.Column(db.Integer, primary_key=True)
    session_id = db.Column(db.Integer, db.ForeignKey('gesture_sessions.id'), nullable=False)
    
    gesture_label = db.Column(db.String(255), nullable=False)
    confidence = db.Column(db.Float, nullable=False)
    
    frame_number = db.Column(db.Integer)
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Simpan gambar crop sebagai path
    image_path = db.Column(db.String(500))
    
    # Metadata tambahan
    frame_width = db.Column(db.Integer)
    frame_height = db.Column(db.Integer)
    bbox_x1 = db.Column(db.Integer)
    bbox_y1 = db.Column(db.Integer)
    bbox_x2 = db.Column(db.Integer)
    bbox_y2 = db.Column(db.Integer)
    
    def to_dict(self):
        return {
            'id': self.id,
            'session_id': self.session_id,
            'gesture_label': self.gesture_label,
            'confidence': round(self.confidence * 100, 2),
            'frame_number': self.frame_number,
            'timestamp': self.timestamp.isoformat(),
            'image_path': self.image_path,
            'bbox': {
                'x1': self.bbox_x1,
                'y1': self.bbox_y1,
                'x2': self.bbox_x2,
                'y2': self.bbox_y2
            }
        }
