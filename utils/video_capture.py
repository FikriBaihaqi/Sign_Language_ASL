import cv2
import threading
from collections import deque
from config import VIDEO_FRAME_SIZE
import json

class VideoCapture:
    """Menangani video capture dari webcam dan real-time detection"""
    
    def __init__(self):
        self.cap = None
        self.frame = None
        self.is_running = False
        self.frame_lock = threading.Lock()
        self.latest_detection = None
        
    def start(self):
        """Mulai capture dari webcam"""
        if self.is_running:
            return False
            
        self.cap = cv2.VideoCapture(0)
        if not self.cap.isOpened():
            return False
            
        self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, VIDEO_FRAME_SIZE[0])
        self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, VIDEO_FRAME_SIZE[1])
        self.cap.set(cv2.CAP_PROP_FPS, 30)
        
        self.is_running = True
        self.thread = threading.Thread(target=self._capture_loop, daemon=True)
        self.thread.start()
        return True
        
    def _capture_loop(self):
        """Loop untuk menangkap frame dari webcam"""
        while self.is_running and self.cap and self.cap.isOpened():
            ret, frame = self.cap.read()
            if ret:
                # Flip frame untuk mirror effect
                frame = cv2.flip(frame, 1)
                with self.frame_lock:
                    self.frame = frame
                    
    def get_frame(self):
        """Ambil frame terbaru"""
        with self.frame_lock:
            return self.frame.copy() if self.frame is not None else None
            
    def set_detection(self, detection_result):
        """Set hasil deteksi terbaru"""
        self.latest_detection = detection_result
        
    def get_detection(self):
        """Ambil hasil deteksi terbaru"""
        return self.latest_detection
        
    def stop(self):
        """Hentikan capture"""
        self.is_running = False
        if self.cap:
            try:
                self.cap.release()
            except:
                pass
        # Don't wait for thread, just set is_running flag
            
    def __del__(self):
        self.stop()

# Global instance
global_video_capture = VideoCapture()

def get_video_capture():
    """Dapatkan instance global video capture"""
    return global_video_capture

def encode_frame_to_jpeg(frame):
    """Encode frame ke JPEG untuk streaming"""
    if frame is None:
        return None
    ret, jpeg = cv2.imencode('.jpg', frame, [cv2.IMWRITE_JPEG_QUALITY, 80])
    if ret:
        return jpeg.tobytes()
    return None

def draw_detection_on_frame(frame, detection_result):
    """Gambar hasil deteksi di frame"""
    if frame is None or detection_result is None:
        return frame
        
    frame = frame.copy()
    
    # Draw bounding box
    if 'bbox' in detection_result:
        x1, y1, x2, y2 = detection_result['bbox']
        cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)
        
        # Draw label
        label = f"{detection_result['label']} ({detection_result['confidence']:.1f}%)"
        label_size, _ = cv2.getTextSize(label, cv2.FONT_HERSHEY_SIMPLEX, 0.6, 2)
        cv2.rectangle(frame, (x1, y1 - 30), (x1 + label_size[0], y1), (0, 255, 0), -1)
        cv2.putText(frame, label, (x1, y1 - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 0), 2)
    
    return frame
