# 06 - Maintenance & Release Notes: TidyCLI

Dokumen ini berisi catatan rilis (*changelog*), prosedur pemeliharaan rutin, alur pelaporan *bug*, serta rencana pengembangan lanjutan untuk menjaga keberlangsungan aplikasi **TidyCLI (`tidy`)**.

---

## 1. Catatan Rilis (*Changelog*)

### v0.1.0 (Rilis Awal / Final Project PMPL 2026)
- Implementasi antarmuka CLI berbasis `argparse` (`tidy scan`, `tidy run`, `tidy undo`, `tidy history`, `tidy rules`, dan `--version`).
- Pemindaian direktori satu level (non-rekursif) melalui modul `scanner.py`.
- Pengaturan kategori ekstensi berbasis JSON (`rules.json`) dengan fallback `Lainnya` dan penanganan file JSON rusak/kosong (`rules.py`).
- Pemindahan file aman dengan penamaan otomatis anti-*overwrite* (contoh: `laporan (1).pdf`) melalui `organizer.py`.
- Pencatatan riwayat eksekusi ke `history.json`, tampilan log riwayat, serta fitur pembatalan sesi terakhir (`undo`) termasuk pembersihan subfolder kosong (`history.py`).
- Pengujian otomatis menggunakan `pytest` (`20 passed` pada seluruh modul dan CLI) serta pengemasan paket via `pyproject.toml`.

---

## 2. Prosedur Pemeliharaan Rutin (*Routine Maintenance*)

1. **Pengelolaan & Backup `rules.json`:**
   - Tambahkan kategori atau ekstensi baru melalui `tidy rules --add <KATEGORI> <EKSTENSI>` atau edit manual `rules.json` (pastikan format JSON valid dan ekstensi diawali titik, misal `.csv`).
   - Simpan salinan cadangan `rules.json` sebelum melakukan perubahan besar agar konfigurasi mudah dipulihkan.
2. **Pembersihan `history.json`:**
   - File `history.json` hanya menyimpan log pemindahan lokal dan tidak di-commit ke repositori (diabaikan oleh `.gitignore`).
   - Jika ukuran `history.json` sudah terlalu besar dan sesi lama tidak perlu di-*undo* lagi, file dapat diarsipkan atau dihapus agar sesi baru dimulai dari awal.
3. **Pembaruan Lingkungan & Pengujian Regresi:**
   - Setiap ada perubahan kode di `src/tidy/`, jalankan ulang seluruh *test suite* dengan `pytest -v` untuk memastikan tidak ada regresi pada fitur yang sudah berjalan.

---

## 3. Alur Pelaporan Bug & Perbaikan (*Issue Tracking*)

Apabila pengguna atau pengembang menemukan *bug*, ikuti alur berikut:
1. **Catat Masalah:** Buka tab **Issues** pada repositori GitHub `FP-PmPL-M-2026/PMPL-Final-Project-Kelompok-19` dengan menyertakan:
   - Perintah yang dijalankan dan pesan error di terminal.
   - Versi Python dan OS yang digunakan (`tidy --version`, `python --version`).
   - Langkah reproduksi masalah.
2. **Perbaikan di Branch Terpisah:** Buat branch baru (contoh: `fix/nama-perbaikan`), perbaiki modul terkait, dan tambahkan test case baru di `tests/`.
3. **Verifikasi & Merge:** Pastikan `pytest -v` lulus 100%, lalu gabungkan ke `main` melalui *Pull Request*.

---

## 4. Rencana Pengembangan Selanjutnya (`v1.1.0`)

Beberapa fitur yang sebelumnya berada di luar ruang lingkup versi awal direncanakan untuk pengembangan lanjutan:
- **Mode Rekursif (`--recursive`):** Opsi opsional untuk merapikan file di dalam subfolder bertingkat.
- **Filter Tambahan:** Pengelompokan atau penyaringan file berdasarkan tanggal modifikasi maupun ukuran file.
- **Selective Undo:** Kemampuan membatalkan sesi tertentu berdasarkan `session_id`, tidak terbatas pada sesi paling akhir saja.
- **Konfigurasi Abaikan (*Ignore Pattern*):** Mendukung daftar file/ekstensi yang dikecualikan agar tidak pernah dipindahkan.
