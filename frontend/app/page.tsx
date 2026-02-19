export default function DashboardPage() {
  return (
    <section>
      <div className="card">
        <h2>Dashboard</h2>
        <p className="muted">
          Aplikasi ini memakai backend Flask + SQLAlchemy (SQL) dan frontend Next.js.
        </p>
      </div>

      <div className="grid">
        <div className="card">
          <p className="muted">Fitur</p>
          <p className="kpi">Deteksi Gambar</p>
          <p className="muted">Upload gambar dan lihat hasil klasifikasi gesture.</p>
        </div>

        <div className="card">
          <p className="muted">Fitur</p>
          <p className="kpi">Session SQL</p>
          <p className="muted">Simpan sesi deteksi dan riwayat gesture ke database SQL.</p>
        </div>
      </div>
    </section>
  );
}
