# Project Requirements & Technology Stack

## 1. Project Requirements

| No. | Requirements      | Description                                                                                     | Status      |
| --- | ----------------- | ----------------------------------------------------------------------------------------------- | ----------- |
| 1   | Python CLI        | Aplikasi berbasis Command Line Interface (CLI) yang dijalankan lewat terminal dengan Python     | Done        |
| 2   | Penerapan SDLC    | Pengerjaan mengikuti fase planning, design, implementation, testing, deployment, dan maintenance | In Progress |
| 3   | Progres di GitHub | Perkembangan proyek dicatat melalui commit bertahap dan dokumentasi di GitHub                   | Done        |
| 4   | JSON Data Storage | Riwayat operasi dan aturan kategori disimpan dalam file JSON                                    | Done        |
| 5   | Input Validation  | Mengecek validitas path folder dan perintah yang dimasukkan user                                | Done        |
| 6   | Error Handling    | Menampilkan pesan yang jelas jika ada file yang gagal diproses                                  | Done        |
| 7   | Dry-Run           | Menampilkan pratinjau hasil sebelum file benar-benar dipindah                                   | Done        |
| 8   | Testing           | Fungsi utama diuji secara otomatis menggunakan pytest                                           | Done        |
| 9   | Deployment        | Aplikasi dikemas dengan `pyproject.toml` agar dapat dijalankan lewat perintah `tidy`            | Done        |

## 2. Functional Requirements

| No. | Requirements       | Description                                                                                             | Status |
| --- | ------------------ | ------------------------------------------------------------------------------------------------------- | ------ |
| 1   | Scan Folder        | Perintah `scan` menampilkan daftar file yang akan dipindah tanpa mengubah isi folder                    | Done   |
| 2   | Scope Folder       | Pemindaian hanya memproses file di level utama folder target, tidak masuk ke subfolder                  | Done   |
| 3   | Categorize File    | Menentukan kategori file dari ekstensinya (gambar, dokumen, video, dll.); sisanya ke `Lainnya`          | Done   |
| 4   | Organize File      | Perintah `run` memindahkan file ke subfolder sesuai kategorinya                                         | Done   |
| 5   | Duplicate Handling | Jika nama file sudah ada di tujuan, file lama tidak ditimpa (nama file baru disesuaikan)                | Done   |
| 6   | Undo               | Perintah `undo` mengembalikan file dari sesi operasi terakhir ke lokasi asal                            | Done   |
| 7   | View History       | Perintah `history` menampilkan daftar operasi pemindahan yang pernah dilakukan                          | Done   |
| 8   | Custom Rules       | Aturan ekstensi ke kategori dapat dilihat dan ditambah lewat perintah `tidy rules` maupun `rules.json`  | Done   |
| 9   | Help               | Perintah `--help` menampilkan daftar perintah dan cara pemakaian                                        | Done   |

## 3. Non-Functional Requirements

| No. | Requirements    | Description                                                                   | Status |
| --- | --------------- | ----------------------------------------------------------------------------- | ------ |
| 1   | Performance     | Folder berisi ratusan file dapat diproses dalam hitungan detik                | Done   |
| 2   | Safety          | File tidak pernah dihapus, hanya dipindahkan ke folder tujuan                 | Done   |
| 3   | Scalability     | Subcommand atau fitur baru mudah ditambahkan ke struktur CLI                  | Done   |
| 4   | Portability     | Berjalan di Windows dan kompatibel lintas OS selama terpasang Python 3        | Done   |
| 5   | Usability       | Perintah singkat, mudah diingat, dan pesan error mudah dipahami               | Done   |
| 6   | Reliability     | Jika satu file gagal diproses, proses untuk file lainnya tetap berjalan       | Done   |
| 7   | Maintainability | Kode dipisah per modul agar mudah dibaca dan diperbaiki                       | Done   |

## 4. Technology Stack

| Layer                | Technology           | Description                                                      | Status |
| -------------------- | -------------------- | ---------------------------------------------------------------- | ------ |
| Programming Language | Python 3             | Bahasa utama untuk membangun aplikasi CLI                        | Done   |
| CLI                  | argparse             | Mengelola subcommand dan argumen di terminal                     | Done   |
| File Handling        | pathlib, shutil      | Membaca isi folder dan memindahkan file                          | Done   |
| Data Storage         | JSON                 | Menyimpan riwayat operasi dan aturan kategori                    | Done   |
| Packaging            | pyproject.toml (pip) | Mengemas aplikasi agar dapat dipasang dan dipanggil lewat `tidy` | Done   |
| Testing              | pytest               | Menjalankan pengujian otomatis menggunakan folder sementara      | Done   |

## 5. Development Tools

| No. | Tools                     | Purpose                                                          | Status |
| --- | ------------------------- | ---------------------------------------------------------------- | ------ |
| 1   | Visual Studio Code        | Editor untuk menulis kode dan dokumentasi                        | Done   |
| 2   | Terminal (PowerShell/CMD) | Menjalankan perintah CLI dan pengujian                           | Done   |
| 3   | Git dan GitHub            | Mengelola versi kode dan mencatat progres SDLC                   | Done   |
| 4   | pip / venv                | Mengelola environment lokal dan instalasi paket (`pytest`, dll.) | Done   |

## 6. Data Storage Requirements

| No. | Requirements          | Description                                                                         | Status |
| --- | --------------------- | ----------------------------------------------------------------------------------- | ------ |
| 1   | Riwayat Operasi       | Setiap pemindahan file dicatat (lokasi asal, lokasi tujuan, waktu) di `history.json` | Done   |
| 2   | Aturan Kategori       | Pemetaan ekstensi ke nama folder kategori disimpan di `rules.json`                  | Done   |
| 3   | Data Undo             | Data sesi di `history.json` dipakai untuk mengembalikan file ke lokasi asal         | Done   |
| 4   | Format Data           | File JSON memakai format yang rapi agar mudah dibaca dan diedit manual              | Done   |
| 5   | Penanganan File Rusak | Jika file JSON kosong atau formatnya rusak, aplikasi memberi pesan dan tidak crash  | Done   |

## 7. Project Environment

| No. | Requirements     | Description          | Status |
| --- | ---------------- | -------------------- | ------ |
| 1   | Operating System | Windows              | Done   |
| 2   | Python Version   | Python 3.10+ (3.14.7) | Done   |
