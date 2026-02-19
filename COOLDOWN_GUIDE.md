# 🆕 Fitur Cooldown/Jeda Gesture

## ✨ Fitur Baru

Telah ditambahkan **Cooldown Timer** untuk menghindari deteksi gesture yang overlap/ketimpa-timpa.

### 📋 Apa itu Cooldown?

Cooldown adalah **jeda waktu minimum antara 2 deteksi gesture berbeda**. 

**Masalah yang dipecahkan:**
- ❌ Gerakan tangan terdeteksi berkali-kali dalam 1-2 detik
- ❌ Hasil deteksi duplicate/ketimpa-timpa
- ✅ Kini: 1 gerakan = 1 record dengan jeda yang jelas

### ⏱️ Cara Kerja

```
Timeline:
Frame ke-10  → "Hello" terdeteksi → RECORD
Frame ke-11  → "Hello" terdeteksi → SKIP (cooldown aktif) 🔴
Frame ke-12  → "Hello" terdeteksi → SKIP (cooldown aktif) 🔴
Frame ke-13  → "Hello" terdeteksi → SKIP (cooldown aktif) 🔴
Frame ke-20  → "Thank You" terdeteksi → RECORD (cooldown selesai) ✅
```

### 🎛️ Mengatur Jeda

Di halaman realtime, ada section baru:

**"⏱️ Jeda Antar Gerakan (ms)"**

```
Default: 1500ms = 1.5 detik

Contoh:
- 500ms   = Jeda sangat cepat (0.5 detik)
- 1000ms  = Jeda normal (1 detik) 
- 1500ms  = Jeda medium (1.5 detik) ← DEFAULT
- 2000ms  = Jeda panjang (2 detik)
- 3000ms  = Jeda extra (3 detik)
```

**Semakin besar nilai = semakin lama jeda antar gesture**

### 🔧 Setting Cooldown

1. **Sebelum start recording:**
   - Ubah input "Jeda Antar Gerakan"
   - Klik tombol "⚙️ Update Jeda"
   - Nilai akan diupdate

2. **Saat Recording:**
   - Setting tersembunyi (tidak bisa diubah)
   - Akan aktif kembali saat stop

### 📊 Visual Indicators

**Di video feed:**
- 🔴 **Cooldown Timer** (pojok kanan bawah)
  - Tampil saat dalam cooldown
  - Menunjukkan sisa waktu dalam detik
  - Putar merah dengan hitungan mundur

- 🔵 **Cooldown Notice** (tengah video)
  - "⏸️ Jeda: 1.5s"
  - Muncul saat gesture terdeteksi
  - Hilang otomatis setelah jeda

### 💾 Di Database

Cooldown **bukan** untuk database. Setiap gesture yang RECORD tetap disimpan normal:

```sql
-- Database tetap record setiap gesture terdeteksi
-- Hanya saat recording, ada filter cooldown
INSERT INTO gesture_records 
  (session_id, gesture_label, confidence, ...)
  VALUES (...) ✅
```

### ⚙️ Technical Details

**Variabel JavaScript:**
```javascript
let lastDetectionTime = 0;        // Waktu deteksi terakhir
let cooldownDuration = 1500;      // Durasi jeda (ms)
let isInCooldown = false;         // Status cooldown
let lastDetectedLabel = null;     // Gesture terakhir
```

**Logika:**
```javascript
now = Date.now()
timeSinceLastDetection = now - lastDetectionTime

if (timeSinceLastDetection < cooldownDuration)
    → SKIP detection (masih cooldown)
else
    → RECORD detection (cooldown selesai)
```

### 🎯 Use Cases

| Skenario | Cooldown | Alasan |
|----------|----------|--------|
| Deteksi cepat | 500ms | Multiple gesture per detik |
| Normal | 1500ms | Gesture terpisah jelas (DEFAULT) |
| Gesture lambat | 2000ms | Pause antar gerakan lebih lama |
| Gesture kompleks | 3000ms | Gerakan detail membutuhkan waktu |

### 🧪 Testing Cooldown

**Quick Test:**
1. Buka http://localhost:5000/realtime
2. Set cooldown ke **5000ms (5 detik)**
3. Klik "Mulai Recording"
4. Lakukan gerakan 1x
5. Lihat timer 5 detik di pojok video
6. Tidak bisa deteksi sampai timer habis

**Verify:**
- Check browser console untuk log: "⏸️ Cooldown active, skipping..."
- Check database: gesture count sesuai (tidak duplicate dalam 1 jeda)

### 📝 Tips

✅ **Gunakan jeda 1500-2000ms** untuk akurasi terbaik  
✅ **Update jeda SEBELUM start recording**  
✅ **Semakin panjang jeda = semakin sedikit duplicate**  
❌ **Jangan gunakan jeda terlalu panjang (>3s) = miss some gestures**  

### 🐛 Troubleshooting

**Q: Gesture saya tidak terekam?**
- A: Cooldown mungkin terlalu panjang. Kurangi nilai jeda.

**Q: Masih banyak duplicate dalam database?**
- A: Naikkan nilai jeda (default 1500ms).

**Q: Timer tidak muncul?**
- A: Pastikan dalam recording mode, lihat tombol "Hentikan" aktif.

### 🔄 Konfigurasi Default (di code)

Untuk change default, edit `realtime.html` line ~516:
```javascript
let cooldownDuration = 1500; // Default 1.5 detik

// Ubah ke:
let cooldownDuration = 2000; // Default 2 detik (lebih panjang)
```

---

**Version:** Real-time + Cooldown v1.1  
**Date:** 2024-01-15
