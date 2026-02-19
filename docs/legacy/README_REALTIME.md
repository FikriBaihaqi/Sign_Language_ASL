# Sign Language Detection - Real-time dengan Database

Aplikasi Sign Language Detection dengan support streaming real-time dari webcam dan database untuk menyimpan hasil gerakan.

## Fitur Baru

✅ **Video Streaming Real-time** - Akses kamera langsung dari browser
✅ **Auto Webcam** - Kamera otomatis terbuka ketika halaman loading
✅ **Database Gesture** - Semua hasil deteksi disimpan ke database SQLite
✅ **Session Recording** - Rekam sesi lengkap dengan timestamp dan metadata
✅ **History & Analytics** - Lihat riwayat session dan detail gerakan

## Setup & Installasi

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

Dependencies yang ditambahkan:
- `flask-sqlalchemy` - ORM untuk database
- `python-dotenv` - Untuk environment variables

### 2. Jalankan Aplikasi
```bash
python app.py
```

Aplikasi akan berjalan di: `http://localhost:5000`

## Menggunakan Fitur Real-time

### Akses Mode Real-time
1. Buka halaman utama: http://localhost:5000
2. Klik tombol "🎥 Real-time Detection" 
3. Atau langsung buka: http://localhost:5000/realtime

### Mulai Recording
1. Kamera akan otomatis hidup saat page load
2. Berikan nama session (opsional)
3. Klik tombol **"⏹️ Mulai Recording"**
4. Lakukan gerakan sign language di depan kamera
5. Klik **"⏹️ Hentikan"** untuk mengakhiri session

### Monitor Detection
Saat recording, Anda bisa melihat:
- **Live Video** - Streaming langsung dari webcam
- **Detection Rate** - Persentase frame yang terdeteksi
- **Real-time Stats** - Jumlah frame, durasi, dll
- **Latest Detections** - Daftar gerakan yang terdeteksi

### Lihat Riwayat
Tab **"Riwayat"** menampilkan:
- List semua session yang pernah dibuat
- Jumlah gerakan per session
- Tanggal dan waktu recording
- Klik session untuk melihat detail lengkap

## Database Structure

### Table: gesture_sessions
Menyimpan informasi setiap session recording:
- `id` - Primary Key
- `session_name` - Nama session
- `start_time` - Waktu mulai
- `end_time` - Waktu selesai
- `total_frames` - Jumlah total frame
- `status` - Status (recording/completed/stopped)

### Table: gesture_records
Menyimpan detail setiap deteksi gerakan:
- `id` - Primary Key
- `session_id` - ID session (FK)
- `gesture_label` - Nama gesture yang terdeteksi
- `confidence` - Confidence score (0-1)
- `frame_number` - Nomor frame
- `timestamp` - Waktu deteksi
- `image_path` - Path ke file crop gesture
- `bbox_*` - Bounding box coordinates
- `frame_width/height` - Ukuran frame

## File Structure Baru

```
d:\Sign Language\
├── app.py (UPDATE - menambah endpoints realtime)
├── config.py (UPDATE - database config)
├── requirements.txt (UPDATE - dependencies)
├── gesture_database.db (NEW - database file)
├── utils/
│   ├── database.py (NEW - database models)
│   ├── video_capture.py (NEW - video capture handler)
│   └── ...
├── templates/
│   ├── realtime.html (NEW - halaman real-time)
│   ├── index.html (UPDATE - tambah link realtime)
│   └── ...
└── static/
    ├── crop/ (NEW - folder untuk crop gesture)
    └── ...
```

## Endpoints API

### Video Streaming
- `GET /video_feed` - MJPEG stream dari webcam

### Session Management
- `POST /start_session` - Mulai session baru
- `POST /stop_session` - Akhiri session
- `POST /process_frame` - Proses frame untuk deteksi
- `GET /session_history` - Ambil riwayat session
- `GET /session_details/<id>` - Detail session tertentu
- `GET /get_current_frame` - Ambil frame terbaru

## Troubleshooting

### Kamera tidak terbuka
- Pastikan browser mendapat izin akses kamera
- Cek permission di browser settings
- Restart browser jika perlu

### Database error
- Hapus file `gesture_database.db` yang ada
- Aplikasi akan auto-create database baru saat startup
- Pastikan folder `static/crop/` exist

### Frame capture lambat
- Reduce frame processing rate di realtime.html (ubah 100ms interval)
- Pastikan model YOLO dan ResNet sudah fully loaded
- Close aplikasi lain yang heavy untuk resources

### Video stream tidak muncul
- Check console browser (F12) untuk error messages
- Pastikan `/video_feed` endpoint accessible
- Verify webcam permission di OS level

## Performance Tips

1. **Adjust Frame Rate** - Edit di `realtime.html` line 280:
   ```javascript
   frameInterval = setInterval(() => {
       // ...
   }, 100);  // Change 100ms ke nilai lebih besar untuk lebih slow
   ```

2. **Database Optimization** - Untuk database besar, gunakan:
   ```python
   # Di app.py
   sessions = GestureSession.query.filter_by(status='completed').limit(50)
   ```

3. **Image Quality** - Reduce JPEG quality di `video_capture.py`:
   ```python
   ret, jpeg = cv2.imencode('.jpg', frame, [cv2.IMWRITE_JPEG_QUALITY, 60])
   ```

## Development Notes

- Aplikasi menggunakan threading untuk video capture
- Database auto-create saat app startup
- Session bisa di-cancel anytime
- All gestures stored dengan crop image untuk reference

## Next Steps / Future Features

- [ ] Export session to CSV/PDF
- [ ] Real-time graph visualization
- [ ] Gesture analytics dashboard
- [ ] Multi-language gesture support
- [ ] Batch processing dari video file
- [ ] WebSocket untuk faster streaming

---

**Developed with ❤️ for Sign Language Recognition**
