# 05 - Deployment & Installation Guide: TidyCLI

Dokumen ini berisi panduan pemasangan (*installation*), konfigurasi lingkungan (*environment setup*), serta langkah verifikasi menjalankan **TidyCLI (`tidy`)** secara lokal pada komputer pengguna.

---

## 1. Prasyarat Sistem (*System Requirements*)

Sebelum melakukan instalasi aplikasi, pastikan perangkat memenuhi spesifikasi berikut:

| Komponen | Spesifikasi Minimum | Keterangan |
| :--- | :--- | :--- |
| **Sistem Operasi** | Windows 10/11, Linux, atau macOS | Diuji secara utama pada Windows 11 (PowerShell / CMD) |
| **Versi Python** | Python 3.10 atau lebih baru | Diuji pada Python 3.14 (64-bit) |
| **Package Manager** | `pip` (versi 22.0+) | Sudah terpasang bawaan bersama Python |
| **Dependensi Eksternal** | Tidak ada (*Zero Runtime Dependencies*) | Menggunakan *standard library* Python (`argparse`, `pathlib`, `shutil`, `json`) |

---

## 2. Langkah Instalasi Aplikasi

### A. Mengunduh Kode Sumber (*Clone Repository*)
Buka terminal (PowerShell / CMD / Bash), lalu salin repositori proyek ke direktori lokal:

```bash
git clone [https://github.com/FP-PmPL-M-2026/PMPL-Final-Project-Kelompok-19.git](https://github.com/FP-PmPL-M-2026/PMPL-Final-Project-Kelompok-19.git)
cd PMPL-Final-Project-Kelompok-19
```

### B. Membuat Virtual Environment (Opsional & Direkomendasikan)
Untuk menjaga isolasi paket Python pada sistem, buat dan aktifkan *virtual environment* terlebih dahulu:

**Windows (PowerShell):**
```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

**Linux / macOS:**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### C. Instalasi Paket `tidy-cli`
Instal proyek menggunakan konfigurasi `pyproject.toml` agar perintah `tidy` terdaftar secara global di terminal:

* **Instalasi Standar (Pengguna Akhir):**
  ```bash
  pip install .
  ```

* **Instalasi Mode Pengembangan (*Editable Mode*):**
  ```bash
  pip install -e .
  ```

---

## 3. Verifikasi Instalasi

Setelah proses `pip install` selesai, jalankan perintah berikut untuk memastikan aplikasi terpasang dengan benar dan dapat dipanggil dari direktori mana saja:

1. **Cek Versi Aplikasi:**
   ```bash
   tidy --version
   ```
   *Output yang diharapkan:* `tidy 0.1.0`

2. **Cek Daftar Perintah Bantuan:**
   ```bash
   tidy --help
   ```
   *Output yang diharapkan:* Menampilkan daftar sub-perintah `scan`, `run`, `undo`, `history`, dan `rules`.

3. **Alternatif Eksekusi Tanpa Instalasi Paket:**
   Apabila aplikasi dijalankan langsung dari folder sumber tanpa `pip install`, gunakan perintah modul Python:
   ```powershell
   $env:PYTHONPATH="src"; python -m tidy --help
   ```

---

## 4. Panduan Penggunaan Dasar Pasca-Deployment

Setelah terpasang, pengguna dapat langsung merapikan direktori mana pun (misalnya folder `Downloads`) dengan alur berikut:

1. **Pratinjau Hasil (*Dry-Run*):**
   ```bash
   tidy scan "C:\Users\NamaUser\Downloads"
   ```
2. **Eksekusi Pemindahan File:**
   ```bash
   tidy run "C:\Users\NamaUser\Downloads"
   ```
3. **Melihat Log Riwayat & Membatalkan (*Undo*):**
   ```bash
   tidy history
   tidy undo
   ```
4. **Melihat atau Menambah Aturan Kategori (`rules.json`):**
   ```bash
   tidy rules
   tidy rules --add Dokumen .csv
   ```

---

## 5. Status Deployment

| Target Lingkungan | Metode Distribusi | Status |
| :--- | :--- | :--- |
| Lokal (`localhost`) | Instalasi paket Python via `pyproject.toml` (`pip install .`) | ✅ Selesai & Terverifikasi |