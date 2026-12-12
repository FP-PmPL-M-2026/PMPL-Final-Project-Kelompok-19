# 04 - Testing Plan & Test Cases: TidyCLI

Dokumen ini berisi rencana pengujian (*Test Plan*), daftar skenario uji (*Test Cases*), dan catatan hasil eksekusi pengujian untuk aplikasi **TidyCLI** menggunakan `pytest` serta uji coba langsung di terminal.

---

## 1. Strategi & Lingkungan Pengujian
- **Framework Pengujian:** `pytest` (`pytest 9.2.0`, pengujian otomatis unit & integrasi).
- **Isolasi Data Uji:** Menggunakan fixture `tmp_path` bawaan `pytest` agar pengujian tidak menyentuh atau merusak folder pengguna yang sebenarnya.
- **Pengujian CLI:** Memverifikasi subcommand `scan`, `run`, `history`, `undo`, `rules`, dan `--help` serta perintah terpasang `tidy --version`.
- **Lingkungan Pengujian:** Windows, Python 3.14.7.

---

## 2. Daftar Skenario Uji (*Test Cases*)

### A. Modul `rules.py` (`tests/test_rules.py`)
| ID | Skenario Uji | Kondisi Awal (*Precondition*) | Hasil yang Diharapkan | Status |
| :--- | :--- | :--- | :--- | :--- |
| TC-R01 | Memuat aturan valid | File `rules.json` berisi pemetaan kategori valid | `load_rules()` mengembalikan dictionary aturan sesuai isi JSON | ✅ Lulus |
| TC-R02 | Pemetaan ekstensi dikenal | Ekstensi `.pdf` atau `.JPG` (case-insensitive) | `resolve_category()` mengembalikan `Dokumen` / `Gambar` | ✅ Lulus |
| TC-R03 | Ekstensi tidak dikenal & tanpa ekstensi | File `data.xyz` dan `README` (tanpa ekstensi) | `resolve_category()` mengembalikan kategori fallback `Lainnya` | ✅ Lulus |
| TC-R04 | File `rules.json` rusak atau kosong | File `rules.json` berisi teks invalid / kosong | Memberikan pesan peringatan jelas dan tidak *crash* (menggunakan aturan default) | ✅ Lulus |
| TC-R05 | Menambah aturan kategori baru | Menambahkan ekstensi `csv` ke kategori `Data` | `add_rule()` menormalisasi menjadi `.csv` dan menyimpannya ke `rules.json` | ✅ Lulus |

### B. Modul `scanner.py` (`tests/test_scanner.py`)
| ID | Skenario Uji | Kondisi Awal (*Precondition*) | Hasil yang Diharapkan | Status |
| :--- | :--- | :--- | :--- | :--- |
| TC-S01 | Pindai file satu level (non-rekursif) | Folder target berisi beberapa file dan subfolder | `scan_directory()` hanya mengembalikan daftar file di level utama; isi subfolder tidak ikut dipindai | ✅ Lulus |
| TC-S02 | Folder target kosong | Folder target tidak memiliki file sama sekali | Mengembalikan list kosong tanpa error | ✅ Lulus |
| TC-S03 | Path folder tidak valid | Path tidak ditemukan atau berupa path file biasa | Memunculkan `FileNotFoundError` / `NotADirectoryError` yang jelas | ✅ Lulus |

### C. Modul `organizer.py` (`tests/test_organizer.py`)
| ID | Skenario Uji | Kondisi Awal (*Precondition*) | Hasil yang Diharapkan | Status |
| :--- | :--- | :--- | :--- | :--- |
| TC-O01 | Mode *dry-run* (`scan`) | Folder target berisi file `.png` dan `.pdf` | `preview_files()` menampilkan rencana tujuan, tidak ada file yang berpindah maupun subfolder yang dibuat | ✅ Lulus |
| TC-O02 | Pemindahan normal (`run`) | Folder target berisi berbagai jenis file | `organize_files()` membuat subfolder kategori yang sesuai dan memindahkan semua file ke lokasi tujuan | ✅ Lulus |
| TC-O03 | Penanganan nama file duplikat | Di subfolder `Dokumen/` sudah ada `laporan.pdf`, lalu ada `laporan.pdf` baru | File lama tidak tertimpa; file baru dinamai ulang otomatis menjadi `laporan (1).pdf` oleh `get_unique_path()` | ✅ Lulus |
| TC-O04 | Penanganan file gagal dipindah | Satu file memicu `PermissionError` / terkunci | Mencatat error untuk file tersebut, proses file lainnya tetap berjalan hingga selesai | ✅ Lulus |

### D. Modul `history.py` (`tests/test_history.py`)
| ID | Skenario Uji | Kondisi Awal (*Precondition*) | Hasil yang Diharapkan | Status |
| :--- | :--- | :--- | :--- | :--- |
| TC-H01 | Mencatat sesi ke `history.json` | Eksekusi `run` memindahkan minimal 1 file | `record_session()` menyimpan `session_id`, `timestamp`, `target_folder`, `total_moved`, dan daftar `moves` | ✅ Lulus |
| TC-H02 | Menampilkan riwayat (`history`) | `history.json` berisi 1 atau lebih sesi | `get_history()` menampilkan daftar sesi secara terurut | ✅ Lulus |
| TC-H03 | Pembatalan sesi terakhir (`undo`) | Baru saja menjalankan `run` pada folder uji | `undo_last_session()` mengembalikan file ke path asal, menghapus subfolder kosong, dan menghapus sesi terakhir dari `history.json` | ✅ Lulus |
| TC-H04 | `undo` saat riwayat kosong / JSON rusak | `history.json` tidak ada, kosong, atau rusak | Mengembalikan status `empty` tanpa *crash* | ✅ Lulus |
| TC-H05 | `undo` saat sebagian file tujuan sudah hilang | Salah satu file hasil `run` sudah dihapus manual | Mencatat file yang hilang pada daftar `missing`, tetap mengembalikan file lain yang masih ada | ✅ Lulus |

### E. Antarmuka CLI (`tests/test_cli.py`)
| ID | Skenario Uji | Perintah Terminal | Hasil yang Diharapkan | Status |
| :--- | :--- | :--- | :--- | :--- |
| TC-C01 | Bantuan CLI | `tidy --help` | Menampilkan daftar subcommand (`scan`, `run`, `undo`, `history`, `rules`) dan keluar dengan kode `0` | ✅ Lulus |
| TC-C02 | Validasi argumen tidak lengkap | `tidy scan` (tanpa argumen folder) | Menampilkan pesan error penggunaan argumen dengan kode keluar `2` | ✅ Lulus |
| TC-C03 | Alur lengkap `scan` → `run` → `history` → `undo` | Dijalankan berurutan pada folder uji | Seluruh perintah berjalan konsisten dan kondisi akhir folder kembali seperti semula | ✅ Lulus |
| TC-C04 | Tambah aturan lewat CLI | `tidy rules --add Desain .fig` | Aturan `.fig` tersimpan ke kategori `Desain` dalam file `rules.json` | ✅ Lulus |

---

## 3. Hasil Eksekusi Pengujian (*Test Execution Summary*)

| Informasi | Detail |
| :--- | :--- |
| **Tanggal Pengujian** | 13 Desember 2026 |
| **Lingkungan Uji** | Windows, Python 3.14.7, pytest 9.2.0 |
| **Perintah Uji** | `pytest -v` |
| **Total Fungsi Uji (*pytest*)** | 20 fungsi uji (mencakup 21 skenario pada tabel di atas) |
| **Lulus (*Passed*)** | 20 (`0.59s`) |
| **Gagal (*Failed*)** | 0 |
| **Verifikasi Perintah CLI** | `tidy --version` → `tidy 0.1.0` |
| **Catatan** | Seluruh pengujian unit dan integrasi modul berjalan menggunakan `tmp_path` tanpa menyentuh file pengguna. |
