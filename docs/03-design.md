# 03 - System Design: TidyCLI

Dokumen ini menjelaskan rancangan arsitektur sistem, interaksi pengguna (*Use Case*), alur kerja (*Flowchart*), pembagian modul kode sumber, serta struktur penyimpanan data JSON pada proyek **TidyCLI**.

---

## 1. Use Case Diagram

Diagram berikut menggambarkan lima perintah utama yang dapat dijalankan pengguna melalui antarmuka terminal **TidyCLI**:

```mermaid
flowchart LR
    User([Pengguna / Developer])

    subgraph TidyCLI ["Sistem TidyCLI (Command Line Interface)"]
        UC1((UC-01: Scan Folder / Dry-Run))
        UC2((UC-02: Run / Rapikan Folder))
        UC3((UC-03: Undo Operasi Terakhir))
        UC4((UC-04: Lihat History Log))
        UC5((UC-05: Kelola Rules JSON))
    end

    User --- UC1
    User --- UC2
    User --- UC3
    User --- UC4
    User --- UC5
```

### Spesifikasi Use Case

| ID | Nama Use Case | Aktor | Precondition | Alur Utama (*Main Flow*) | Alur Alternatif / Error | Postcondition |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **UC-01** | Scan Folder (`tidy scan <folder>`) | Pengguna | Folder target tersedia | 1. Pengguna menjalankan `tidy scan <folder>`.<br>2. Sistem memindai file level utama dan mencocokkan ekstensi dengan `rules.json`.<br>3. Sistem menampilkan daftar rencana pemindahan tanpa mengubah file. | Jika folder tidak valid, tampilkan error (`exit code 1`). Jika kosong, tampilkan pesan folder kosong. | Tidak ada file yang berpindah dan folder tetap utuh. |
| **UC-02** | Rapikan Folder (`tidy run <folder>`) | Pengguna | Folder target tersedia | 1. Pengguna menjalankan `tidy run <folder>`.<br>2. Sistem membuat subfolder kategori bila belum ada.<br>3. Sistem memindahkan file (menyesuaikan nama jika duplikat) dan mencatat sesi ke `history.json`. | Jika file terkunci (`OSError`), tampilkan peringatan dan lanjutkan memproses file lain. | File tersusun di subfolder kategori dan sesi tercatat di `history.json`. |
| **UC-03** | Undo Operasi Terakhir (`tidy undo`) | Pengguna | `history.json` berisi minimal 1 sesi | 1. Pengguna menjalankan `tidy undo`.<br>2. Sistem membaca sesi terakhir.<br>3. Sistem mengembalikan file ke path asal, menghapus subfolder kosong, lalu menghapus sesi dari `history.json`. | Jika riwayat kosong/rusak, tampilkan info tidak ada riwayat. Jika sebagian file hilang, catat peringatan dan lanjutkan file lain. | File kembali ke lokasi asal sebelum `run` terakhir. |
| **UC-04** | Lihat History Log (`tidy history`) | Pengguna | Terminal aktif | 1. Pengguna menjalankan `tidy history`.<br>2. Sistem membaca `history.json` dan menampilkan daftar sesi (`session_id`, waktu, folder target, jumlah file). | Jika belum ada riwayat atau file rusak, tampilkan pesan belum ada riwayat eksekusi. | Pengguna melihat ringkasan riwayat pemindahan. |
| **UC-05** | Kelola Rules JSON (`tidy rules`) | Pengguna | Terminal aktif | 1. `tidy rules` menampilkan seluruh kategori & ekstensi aktif.<br>2. `tidy rules --add <KATEGORI> <EKSTENSI>` menambahkan ekstensi baru ke `rules.json`. | Jika `rules.json` rusak/hilang saat dibaca, sistem fallback ke aturan default dengan pesan peringatan. | Aturan baru tersimpan permanen di `rules.json`. |

---

## 2. Flowchart Alur Kerja Sistem

### A. Flowchart Perintah `tidy run <folder>`
Menggambarkan proses validasi direktori target, pemindaian file satu level (non-rekursif), pencocokan ekstensi dengan `rules.json`, penyelesaian konflik nama file, hingga pencatatan log ke `history.json`:

```mermaid
flowchart TD
    A([Mulai: tidy run folder]) --> B{Folder target valid?}
    B -- Tidak --> C[Tampilkan pesan error & keluar]
    B -- Ya --> D[Muat aturan kategori dari rules.json]
    D --> E[Pindai file 1 level di folder target]
    E --> F{Ada file ditemukan?}
    F -- Tidak --> G[Tampilkan info folder kosong / sudah rapi]
    F -- Ya --> H[Cek ekstensi & tentukan subfolder kategori]
    H --> I[Buat subfolder kategori jika belum ada]
    I --> J{Nama file sudah ada di tujuan?}
    J -- Ya --> K["Ubah nama otomatis (misal: file (1).ext)"]
    J -- Tidak --> L[Gunakan nama file asli]
    K --> M[Pindahkan file ke subfolder tujuan]
    L --> M
    M --> N[Simpan pasangan path asal & tujuan ke list sesi]
    N --> O{Masih ada file berikutnya?}
    O -- Ya --> H
    O -- Tidak --> P[Tulis sesi ke history.json & tampilkan ringkasan]
    P --> Q([Selesai])
```

### B. Flowchart Perintah `tidy undo`
Menggambarkan proses pembacaan sesi terakhir dari `history.json` untuk mengembalikan file ke lokasi semula dan membersihkan subfolder kategori apabila sudah kosong:

```mermaid
flowchart TD
    A([Mulai: tidy undo]) --> B{File history.json ada & tidak kosong?}
    B -- Tidak --> C[Tampilkan info tidak ada riwayat undo]
    B -- Ya --> D[Ambil sesi eksekusi terakhir dari history.json]
    D --> E[Ambil satu item pemindahan file]
    E --> F{File masih ada di path tujuan?}
    F -- Ya --> G[Kembalikan file ke path asal]
    F -- Tidak --> H[Catat peringatan file tidak ditemukan]
    G --> I{Masih ada file lain di sesi ini?}
    H --> I
    I -- Ya --> E
    I -- Tidak --> J[Hapus subfolder kategori jika sudah kosong]
    J --> K[Hapus sesi tersebut dari history.json]
    K --> L[Tampilkan ringkasan hasil undo]
    L --> M([Selesai])
```

---

## 3. Arsitektur & Desain Modul (`src/tidy/`)

Kode sumber dipecah berdasarkan prinsip *Separation of Concerns* agar setiap komponen memiliki tanggung jawab tunggal dan mudah diuji secara terpisah:

| Nama File | Peran & Tanggung Jawab | Fungsi / Komponen Utama |
| :--- | :--- | :--- |
| `__init__.py` | Mendefinisikan metadata paket Python `tidy` dan nomor versi aplikasi (`__version__`). | `__version__` |
| `__main__.py` | Memungkinkan eksekusi paket langsung melalui perintah `python -m tidy`. | Memanggil `cli.main()` |
| `cli.py` | *Entry point* antarmuka CLI; mengurai argumen terminal dengan `argparse` dan mengarahkan perintah ke modul terkait. | `main()`, `create_parser()` |
| `scanner.py` | Memindai isi direktori target pada satu level (non-rekursif) dan menyaring hanya item bertipe file. | `scan_directory(folder_path)` |
| `rules.py` | Memuat, memvalidasi, menampilkan, dan menambahkan aturan pemetaan ekstensi pada `rules.json`. | `load_rules()`, `resolve_category(ext)`, `add_rule()` |
| `organizer.py` | Menjalankan simulasi pratinjau (`scan`), menyelesaikan bentrok nama file, dan memindahkan file (`run`). | `preview_files()`, `organize_files()`, `get_unique_path()` |
| `history.py` | Mencatat riwayat pemindahan ke `history.json`, menampilkan log riwayat (`history`), dan memproses pembatalan (`undo`). | `record_session()`, `get_history()`, `undo_last_session()` |

### Alur Pemanggilan Antar-Modul
```text
Terminal (tidy <command> atau python -m tidy <command>)
       │
       ▼
  [ __main__.py ] ──► [ cli.py ]
                          ├──► scanner.py   (Ambil daftar file 1 level)
                          ├──► rules.py     (Cocokkan ekstensi → kategori)
                          ├──► organizer.py (Simulasi dry-run / pindahkan file)
                          └──► history.py   (Baca & tulis history.json / proses undo)
```

---

## 4. Desain Skema Data (JSON Data Storage)

Aplikasi tidak menggunakan basis data relasional (SQL), melainkan menyimpan konfigurasi dan riwayat dalam format JSON yang ringan dan mudah dibaca:

### A. Skema `rules.json`
Menyimpan pemetaan kategori folder terhadap daftar ekstensi file (huruf kecil dengan awalan titik):

```json
{
  "Gambar": [".jpg", ".jpeg", ".png", ".gif", ".svg", ".webp"],
  "Dokumen": [".pdf", ".doc", ".docx", ".xls", ".xlsx", ".ppt", ".pptx", ".txt", ".md"],
  "Video": [".mp4", ".mkv", ".avi", ".mov"],
  "Audio": [".mp3", ".wav", ".flac", ".aac"],
  "Arsip": [".zip", ".rar", ".7z", ".tar", ".gz"],
  "Aplikasi": [".exe", ".msi", ".bat", ".sh"]
}
```

### B. Skema `history.json`
Menyimpan daftar sesi eksekusi `tidy run` dalam bentuk *array* objek JSON sebagai dasar fitur audit (`tidy history`) dan pembatalan (`tidy undo`):

```json
[
  {
    "session_id": "20261210-233000",
    "timestamp": "2026-12-10 23:30:00",
    "target_folder": "C:/Users/User/Downloads",
    "total_moved": 2,
    "moves": [
      {
        "source": "C:/Users/User/Downloads/laporan_pmpl.pdf",
        "destination": "C:/Users/User/Downloads/Dokumen/laporan_pmpl.pdf"
      },
      {
        "source": "C:/Users/User/Downloads/flowchart.png",
        "destination": "C:/Users/User/Downloads/Gambar/flowchart.png"
      }
    ]
  }
]
```