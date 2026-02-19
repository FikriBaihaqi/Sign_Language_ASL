# Sign Language Fullstack (Rapi)

Struktur baru memisahkan backend API dan frontend agar kode lebih clean dan mudah dikembangkan.

## Arsitektur

- `backend/` → Flask API + SQLAlchemy (database SQL)
- `frontend/` → Next.js App Router
- `backend/model/` → model inference (`best.pt`, `resnet.pth`, `class_names.json`)
- `legacy/flask_app/` → kode Flask lama (dipindahkan agar root bersih)
- `docs/legacy/` → dokumentasi lama

## 1) Jalankan Backend (Flask + SQL)

```bash
cd backend
pip install -r requirements.txt
python run.py
```

Default API: `http://localhost:5000/api`

### Endpoint utama
- `GET /api/health`
- `POST /api/detect`
- `POST /api/sessions/start`
- `POST /api/sessions/process-frame`
- `POST /api/sessions/stop`
- `GET /api/sessions`
- `GET /api/sessions/:id`

## 2) Jalankan Frontend (Next.js)

```bash
cd frontend
npm install
```

Buat `.env.local` dari `.env.local.example`:

```env
NEXT_PUBLIC_API_URL=http://localhost:5000/api
```

Lalu jalankan:

```bash
npm run dev
```

Frontend: `http://localhost:3000`

## Catatan SQL Database

Secara default backend memakai SQLite via SQLAlchemy (`backend/app.db`) yang termasuk SQL database.

Jika ingin PostgreSQL/MySQL, set environment variable `DATABASE_URL` sebelum menjalankan backend.

Contoh PostgreSQL:

```env
DATABASE_URL=postgresql+psycopg2://user:password@localhost:5432/sign_language
```

## Keuntungan struktur ini

- Kode lebih modular (routes, services, models terpisah)
- Frontend lebih modern dan maintainable (Next.js)
- API siap dikembangkan untuk mobile/web lain
- Data session gesture tersimpan rapi di SQL
