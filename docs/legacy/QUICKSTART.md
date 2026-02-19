# 🚀 Quick Start Guide - Real-time Sign Language Detection

## Instalasi Cepat (5 menit)

### 1️⃣ Install Dependencies
```bash
pip install -r requirements.txt
```

### 2️⃣ Jalankan Aplikasi
```bash
python app.py
```

Anda akan melihat:
```
WARNING in app.runserver...
 * Running on http://127.0.0.1:5000
 * Press CTRL+C to quit
```

### 3️⃣ Buka Browser
- **Halaman Utama**: http://localhost:5000
- **Mode Real-time**: http://localhost:5000/realtime

---

## 💡 Cara Menggunakan Real-time Mode

### Mode 1: Upload Gambar (Original)
1. Buka http://localhost:5000
2. Upload gambar yang berisi gerakan tangan
3. Klik **"Deteksi Sekarang"** 
4. Lihat hasil deteksi

### Mode 2: Real-time Video (BARU!) ✨
1. Buka http://localhost:5000/realtime
2. **Kamera otomatis akan terbuka** saat page load
3. Berikan **nama session** (opsional, bisa pakai default)
4. Klik **"Mulai Recording"** untuk memulai
5. Posisikan tangan di depan kamera
6. Lakukan gerakan sign language
7. Klik **"Hentikan"** saat selesai
8. Lihat history hasil gerakan di tab **"Riwayat"**

### Apa yang Disimpan?
Setiap kali Anda recording:
- ✅ **Session** - Informasi kapan recording dilakukan
- ✅ **Gesture Records** - Setiap gerakan yang terdeteksi
- ✅ **Metadata** - Frame number, confidence, bounding box
- ✅ **Crop Images** - Gambar potongan setiap gerakan
- ✅ **Timestamp** - Waktu deteksi yang akurat

---

## 📊 Fitur per UI Element

| Elemen | Fungsi |
|--------|--------|
| 🎥 Video Feed | Tampilan live dari webcam Anda |
| ⏹️ Mulai Recording | Mulai session baru dan deteksi gerakan |
| ⏹️ Hentikan | Akhiri session dan simpan ke database |
| 📊 Total Frame | Jumlah frame yang sudah diproses |
| ✋ Gerakan Terdeteksi | Berapa banyak gerakan yang terdeteksi |
| ⏱️ Duration | Berapa lama durasi recording |
| 📈 Detection Rate | Persentase frame yang terdeteksi gestur |
| 🔍 Deteksi Terbaru | Gerakan terbaru yang terdeteksi dengan score |
| 📚 Riwayat | Daftar semua session yang pernah dibuat |

---

## 🗄️ Database Info

### File Database
```
d:\Sign Language\gesture_database.db
```

### Tabel
1. **gesture_sessions** - Menyimpan session recording
2. **gesture_records** - Menyimpan detail setiap gerakan

### Mengakses Database
Untuk melihat data dengan tools lain:
```bash
# Menggunakan SQLite CLI
sqlite3 gesture_database.db

# Query untuk melihat semua sessions
SELECT * FROM gesture_sessions;

# Query untuk melihat semua gestures dari session tertentu
SELECT * FROM gesture_records WHERE session_id = 1;
```

---

## ⚙️ Troubleshooting

### ❌ Kamera tidak terbuka
**Solusi:**
1. Check browser permission untuk camera
2. Buka Settings → Privacy → Camera
3. Pastikan aplikasi Flask permission-nya allow
4. Restart browser

### ❌ Database Error
**Solusi:**
1. Hapus file `gesture_database.db`
2. Restart aplikasi
3. Database akan auto-create

### ❌ Frame capture sangat lambat
**Solusi:**
1. Tutup aplikasi lain
2. Pastikan webcam sudah tancap dengan baik
3. Cek quality webcam (minimal 30 FPS recommended)

### ❌ Model not found errors
**Pastikan file ada:**
```
model/
  ├── best.pt (YOLO model)
  ├── resnet.pth (Classifier model)
  └── class_names.json (Class list)
```

---

## 📁 File Structure (After Update)

```
d:\Sign Language\
├── app.py ← UPDATED
├── config.py ← UPDATED
├── requirements.txt ← UPDATED
├── README_REALTIME.md ← NEW
├── QUICKSTART.md ← NEW
├── gesture_database.db ← NEW (auto-created)
├── model/
│   ├── best.pt
│   ├── resnet.pth
│   └── class_names.json
├── utils/
│   ├── database.py ← NEW
│   ├── video_capture.py ← NEW
│   ├── detector.py
│   ├── classifier.py
│   └── pipeline.py
├── templates/
│   ├── realtime.html ← NEW
│   ├── index.html ← UPDATED
│   └── result.html
└── static/
    ├── crop/ ← NEW (gesture crops)
    ├── uploads/
    ├── results/
    └── logs/
```

---

## 🔧 Advanced Config (Optional)

Edit `config.py` untuk customize:

```python
# Ubah FPS video
VIDEO_FPS = 60  # Default: 30

# Ubah ukuran frame
VIDEO_FRAME_SIZE = (1280, 720)  # Default: (640, 480)

# Database path (jika ingin di tempat lain)
SQLALCHEMY_DATABASE_URI = "sqlite:///path/to/database.db"
```

---

## 📈 Contoh Output Database

### Session Table
```
id | session_name        | start_time          | status    | total_frames
---|---------------------|---------------------|-----------|-------------
1  | Session_Realtime    | 2024-01-15 14:30:00 | completed | 1200
2  | Gerakan_Tangan_1    | 2024-01-15 14:35:00 | completed | 850
```

### Gesture Records Table
```
id | session_id | gesture_label | confidence | frame_number | timestamp
---|------------|---------------|------------|--------------|------------------
1  | 1          | Hello         | 0.95       | 10           | 2024-01-15 14:30:05
2  | 1          | Thank You     | 0.87       | 25           | 2024-01-15 14:30:10
3  | 1          | I Love You    | 0.92       | 40           | 2024-01-15 14:30:15
```

---

## 💾 Mengexport Data

### Export Session to JSON
```python
import json
from utils.database import GestureSession

session = GestureSession.query.get(1)
data = session.to_dict()
data['gestures'] = [g.to_dict() for g in session.gestures]

with open('session_export.json', 'w') as f:
    json.dump(data, f, indent=2)
```

---

## 🎯 Next Steps

✅ **Sekarang Anda bisa:**
- Capture gerakan sign language secara real-time
- Simpan hasil ke database otomatis
- Lihat history dan analytics

🔮 **Fitur yang bisa ditambah:**
- Export ke CSV/PDF
- Real-time graph visualization
- Mobile app version
- Multi-user support
- Cloud sync

---

## 📞 Support

Jika ada error:
1. Buka console browser (F12)
2. Lihat error message
3. Cek file model ada
4. Cek database file tidak corrupt

**Happy Sign Language Detection! 🤟**
