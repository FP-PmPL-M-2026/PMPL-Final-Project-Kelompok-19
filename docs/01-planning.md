# 01 - Project Planning: TidyCLI

## 1. Latar Belakang & Masalah
Direktori penyimpanan lokal seperti `Downloads` atau `Desktop` pada sistem operasi Windows sering kali menumpuk berbagai jenis file (dokumen, gambar, video, arsip, installer) dalam satu tempat. Merapikan file-file tersebut secara manual memakan waktu, rentan salah pindahkan, serta tidak memiliki fitur pembatalan (*undo*) apabila terjadi kesalahan pengelompokan.

## 2. Tujuan Proyek
Membangun **TidyCLI** (`tidy`), aplikasi berbasis *Command Line Interface* (CLI) menggunakan Python 3 yang mampu memindai, mengelompokkan, dan memindahkan file ke subfolder kategori secara otomatis, aman, cepat, serta dapat dibatalkan (*undo*).

## 3. Ruang Lingkup (*Scope*)
**Termasuk dalam ruang lingkup (v1.0.0):**
- Pratinjau daftar file yang akan dipindahkan tanpa mengubah isi folder (*dry-run* via `tidy scan <folder>`).
- Pemindahan file secara otomatis ke subfolder kategori berdasarkan ekstensi (`tidy run <folder>`).
- Pencatatan log riwayat eksekusi ke penyimpanan JSON (`history.json`) dan fitur pembatalan sesi terakhir (`tidy undo`, `tidy history`).
- Pengaturan dan penambahan aturan kategori ekstensi melalui `rules.json` dan perintah `tidy rules` (`--add`).
- Pencegahan penimpaan file (*overwrite*) apabila ditemukan nama file yang sama di subfolder tujuan.
- Pemrosesan satu level direktori (non-rekursif) pada folder target.

**Di luar ruang lingkup (rencana pengembangan selanjutnya):**
- Antarmuka grafis (GUI) maupun aplikasi berbasis web.
- Penggunaan basis data relasional (SQLite/MySQL); penyimpanan cukup menggunakan *JSON Data Storage*.
- Pemindaian rekursif ke dalam subfolder bertingkat, filter berdasarkan ukuran/tanggal file, serta penjadwalan otomatis di latar belakang.

## 4. Pembagian Tugas Tim (Kelompok 19)

| Anggota | NRP | Fokus Tanggung Jawab Awal |
| :--- | :--- | :--- |
| **Rafif Anggarazka Handrian** | 5053261036 | Inisialisasi repositori, dokumentasi *Requirements* (`02-requirement.md`), serta modul inti *scanner* & *organizer*. |
| **Muhammad Firjatullah** | 5053261008 | Dokumentasi *Project Planning* (`01-planning.md`), *System Design* (`03-design.md`), serta modul aturan (`rules`) & riwayat (`history`/`undo`). |

## 5. Rencana Jadwal Pengerjaan (SDLC)

| Tahap | Fase SDLC | Target Luaran (*Deliverable*) | Status |
| :--- | :--- | :--- | :--- |
| **Tahap 1** | Planning & Requirement | `README.MD`, `docs/01-planning.md`, `docs/02-requirement.md` | ✅ Selesai |
| **Tahap 2** | System Design | `docs/03-design.md` (Use Case, Flowchart `run` & `undo`, Arsitektur Modul, Skema JSON) | ✅ Selesai |
| **Tahap 3** | Implementation | Kode sumber modular di `src/tidy/` (`cli.py`, `scanner.py`, `rules.py`, `organizer.py`, `history.py`) | ✅ Selesai |
| **Tahap 4** | Testing | Pengujian otomatis dengan `pytest` (`tests/`) dan dokumentasi `docs/04-testing.md` | ✅ Selesai |
| **Tahap 5** | Deployment & Maintenance | Packaging `pyproject.toml` (`pip install .`), rilis `v1.0.0`, `docs/05-deployment.md`, `docs/06-maintenance.md` | ⏳ Berikutnya |

## 6. Analisis Risiko & Mitigasi

| Risiko | Dampak | Strategi Mitigasi |
| :--- | :--- | :--- |
| File tertimpa karena nama identik | Kehilangan data pengguna | Menambahkan penomoran unik otomatis (contoh: `file (1).pdf`) jika nama file sudah ada di tujuan. |
| Salah target folder saat merapikan | Struktur folder pengguna berubah tidak diinginkan | Menyediakan mode pratinjau (`tidy scan`) sebelum eksekusi dan fitur pembatalan (`tidy undo`). |
| File sedang dikunci/dibuka aplikasi lain | Proses berhenti mendadak (*crash*) | Menangani `PermissionError` dan `OSError` dengan peringatan di terminal tanpa menghentikan file lainnya. |