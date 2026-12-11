# 04 - Testing Plan & Test Cases: TidyCLI

Dokumen ini berisi rencana pengujian (*Test Plan*), daftar skenario uji (*Test Cases*), dan catatan hasil eksekusi pengujian untuk aplikasi **TidyCLI** menggunakan `pytest` serta uji coba langsung di terminal.

---

## 1. Strategi & Lingkungan Pengujian
- **Framework Pengujian:** `pytest` (pengujian otomatis unit & integrasi).
- **Isolasi Data Uji:** Menggunakan fixture `tmp_path` bawaan `pytest` agar pengujian tidak menyentuh atau merusak folder pengguna yang sebenarnya.
- **Pengujian Manual (End-to-End CLI):** Menjalankan perintah `tidy scan`, `tidy run`, `tidy history`, `tidy undo`, dan `tidy --help` pada folder uji coba sementara di terminal Windows (PowerShell/CMD).
- **Target Lingkungan:** Windows, Python 3.10+.

---

## 2. Daftar Skenario Uji (*Test Cases*)

### A. Modul `rules.py` (`tests/test_rules.py`)
| ID | Skenario Uji | Kondisi Awal (*Precondition*) | Hasil yang Diharapkan | Status |
| :--- | :--- | :--- | :--- | :--- |
| TC-R01 | Memuat aturan valid | File `rules.json` berisi pemetaan kategori valid | `load_rules()` mengembalikan dictionary aturan sesuai isi JSON | ⏳ Belum Dijalankan |
| TC-R02 | Pemetaan ekstensi dikenal | Ekstensi `.pdf` atau `.JPG` (case-insensitive) | `resolve_category()` mengembalikan `Dokumen` / `Gambar` | ⏳ Belum Dijalankan |
| TC-R03 | Ekstensi tidak dikenal & tanpa ekstensi | File `data.xyz` dan `README` (tanpa ekstensi) | `resolve_category()` mengembalikan kategori fallback `Lainnya` | ⏳ Belum Dijalankan |
| TC-R04 | File `rules.json` rusak atau kosong | File `rules.json` berisi teks invalid / kosong | Memberikan pesan peringatan jelas dan tidak *crash* (menggunakan aturan default atau batal dengan aman) | ⏳ Belum Dijalankan |

### B. Modul `scanner.py` (`tests/test_scanner.py`)
| ID | Skenario Uji | Kondisi Awal (*Precondition*) | Hasil yang Diharapkan | Status |
| :--- | :--- | :--- | :--- | :--- |
| TC-S01 | Pindai file satu level (non-rekursif) | Folder target berisi beberapa file dan subfolder | `scan_directory()` hanya mengembalikan daftar file di level utama; isi subfolder tidak ikut dipindai | ⏳ Belum Dijalankan |
| TC-S02 | Folder target kosong | Folder target tidak memiliki file sama sekali | Mengembalikan list kosong tanpa error | ⏳ Belum Dijalankan |
| TC-S03 | Path folder tidak valid | Path tidak ditemukan atau berupa path file biasa | Memunculkan error validasi yang jelas dan tertangani | ⏳ Belum Dijalankan |

### C. Modul `organizer.py` (`tests/test_organizer.py`)
| ID | Skenario Uji | Kondisi Awal (*Precondition*) | Hasil yang Diharapkan | Status |
| :--- | :--- | :--- | :--- | :--- |
| TC-O01 | Mode *dry-run* (`scan`) | Folder target berisi file `.png` dan `.pdf` | `preview_files()` menampilkan rencana tujuan, tidak ada file yang berpindah maupun subfolder yang dibuat | ⏳ Belum Dijalankan |
| TC-O02 | Pemindahan normal (`run`) | Folder target berisi berbagai jenis file | `organize_files()` membuat subfolder kategori yang sesuai dan memindahkan semua file ke lokasi tujuan | ⏳ Belum Dijalankan |
| TC-O03 | Penanganan nama file duplikat | Di subfolder `Dokumen/` sudah ada `laporan.pdf`, lalu ada `laporan.pdf` baru | File lama tidak tertimpa; file baru dinamai ulang otomatis (misal `laporan (1).pdf`) oleh `get_unique_path()` | ⏳ Belum Dijalankan |
| TC-O04 | Penanganan file gagal dipindah | Satu file memicu `PermissionError` / terkunci | Menampilkan pesan error untuk file tersebut, proses file lainnya tetap berjalan hingga selesai | ⏳ Belum Dijalankan |

### D. Modul `history.py` (`tests/test_history.py`)
| ID | Skenario Uji | Kondisi Awal (*Precondition*) | Hasil yang Diharapkan | Status |
| :--- | :--- | :--- | :--- | :--- |
| TC-H01 | Mencatat sesi ke `history.json` | Eksekusi `run` memindahkan minimal 1 file | `record_session()` menyimpan `session_id`, `timestamp`, `target_folder`, `total_moved`, dan daftar `moves` | ⏳ Belum Dijalankan |
| TC-H02 | Menampilkan riwayat (`history`) | `history.json` berisi 1 atau lebih sesi | `get_history()` menampilkan daftar sesi secara terurut dan mudah dibaca | ⏳ Belum Dijalankan |
| TC-H03 | Pembatalan sesi terakhir (`undo`) | Baru saja menjalankan `run` pada folder uji | `undo_last_session()` mengembalikan file ke path asal, menghapus subfolder kosong, dan menghapus sesi terakhir dari `history.json` | ⏳ Belum Dijalankan |
| TC-H04 | `undo` saat riwayat kosong / JSON rusak | `history.json` tidak ada, kosong, atau rusak | Menampilkan pesan informatif tanpa *crash* | ⏳ Belum Dijalankan |
| TC-H05 | `undo` saat sebagian file tujuan sudah hilang | Salah satu file hasil `run` sudah dihapus/dipindah manual | Mencatat peringatan file tidak ditemukan, tetap mengembalikan file lain yang masih ada | ⏳ Belum Dijalankan |

### E. Antarmuka CLI (`tests/test_cli.py`)
| ID | Skenario Uji | Perintah Terminal | Hasil yang Diharapkan | Status |
| :--- | :--- | :--- | :--- | :--- |
| TC-C01 | Bantuan CLI | `tidy --help` | Menampilkan daftar subcommand (`scan`, `run`, `undo`, `history`) dan deskripsinya | ⏳ Belum Dijalankan |
| TC-C02 | Validasi argumen tidak lengkap | `tidy scan` (tanpa argumen folder) | Menampilkan pesan error penggunaan argumen yang jelas | ⏳ Belum Dijalankan |
| TC-C03 | Alur lengkap `scan` → `run` → `history` → `undo` | Dijalankan berurutan pada folder uji | Seluruh perintah berjalan konsisten dan kondisi akhir folder kembali seperti semula | ⏳ Belum Dijalankan |

---

## 3. Hasil Eksekusi Pengujian (*Test Execution Summary*)

> **Status Saat Ini:** Pengujian belum dijalankan karena implementasi modul kode di `src/tidy/` dan file unit test di `tests/` masih dalam pengerjaan.

| Informasi | Detail |
| :--- | :--- |
| **Tanggal Pengujian** | `-` *(diisi setelah `pytest` dijalankan)* |
| **Perintah Uji** | `pytest -v` |
| **Total Test Case** | 19 skenario |
| **Lulus (*Passed*)** | - |
| **Gagal (*Failed*)** | - |
| **Catatan** | Isi hasil eksekusi aktual dan lampirkan output terminal setelah tahap Implementation & unit testing selesai. |
