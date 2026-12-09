# Project Requirements & Technology Stack

## 1. Project Requirements

| No. | Requirements      | Description                                                                                 | Status  |
| --- | ----------------- | ------------------------------------------------------------------------------------------- | ------- |
| 1   | Python CLI        | Aplikasi berbasis Command Line Interface (CLI) yang dijalankan lewat terminal dengan Python | Planned |
| 2   | Penerapan SDLC    | Pengerjaan mengikuti fase planning, design, implementation, testing, deployment, dan maintenance | Planned |
| 3   | Progres di GitHub | Perkembangan proyek dicatat melalui commit bertahap dan dokumentasi di GitHub               | Planned |
| 4   | JSON Data Storage | Riwayat operasi dan aturan kategori disimpan dalam file JSON                                | Planned |
| 5   | Input Validation  | Mengecek validitas path folder dan perintah yang dimasukkan user                            | Planned |
| 6   | Error Handling    | Menampilkan pesan yang jelas jika ada file yang gagal diproses                              | Planned |
| 7   | Dry-Run           | Menampilkan pratinjau hasil sebelum file benar-benar dipindah                               | Planned |
| 8   | Testing           | Fungsi utama diuji secara otomatis menggunakan pytest                                       | Planned |
| 9   | Deployment        | Aplikasi dikemas dengan `pyproject.toml` agar dapat dijalankan lewat perintah `tidy`        | Planned |

## 2. Functional Requirements

| No. | Requirements       | Description                                                                                     | Status  |
| --- | ------------------ | ----------------------------------------------------------------------------------------------- | ------- |
| 1   | Scan Folder        | Perintah `scan` menampilkan daftar file yang akan dipindah tanpa mengubah isi folder            | Planned |
| 2   | Scope Folder       | Pemindaian hanya memproses file di level utama folder target, tidak masuk ke subfolder          | Planned |
| 3   | Categorize File    | Menentukan kategori file dari ekstensinya (gambar, dokumen, video, dll.); sisanya ke `Lainnya`  | Planned |
| 4   | Organize File      | Perintah `run` memindahkan file ke subfolder sesuai kategorinya                                 | Planned |
| 5   | Duplicate Handling | Jika nama file sudah ada di tujuan, file lama tidak ditimpa (nama file baru disesuaikan)        | Planned |
| 6   | Undo               | Perintah `undo` mengembalikan file dari sesi operasi terakhir ke lokasi asal                    | Planned |
| 7   | View History       | Perintah `history` menampilkan daftar operasi pemindahan yang pernah dilakukan                  | Planned |
| 8   | Custom Rules       | Aturan ekstensi ke kategori dapat diubah secara manual melalui file `rules.json`                | Planned |
| 9   | Help               | Perintah `--help` menampilkan daftar perintah dan cara pemakaian                                | Planned |

## 3. Non-Functional Requirements

| No. | Requirements    | Description                                                                   | Status  |
| --- | --------------- | ----------------------------------------------------------------------------- | ------- |
| 1   | Performance     | Folder berisi ratusan file dapat diproses dalam hitungan detik                | Planned |
| 2   | Safety          | File tidak pernah dihapus, hanya dipindahkan ke folder tujuan                 | Planned |
| 3   | Scalability     | Subcommand atau fitur baru mudah ditambahkan ke struktur CLI                  | Planned |
| 4   | Portability     | Berjalan di Windows dan kompatibel lintas OS selama terpasang Python 3        | Planned |
| 5   | Usability       | Perintah singkat, mudah diingat, dan pesan error mudah dipahami               | Planned |
| 6   | Reliability     | Jika satu file gagal diproses, proses untuk file lainnya tetap berjalan       | Planned |
| 7   | Maintainability | Kode dipisah per modul agar mudah dibaca dan diperbaiki                       | Planned |

## 4. Technology Stack

| Layer                | Technology            | Description                                                          | Status  |
| -------------------- | --------------------- | -------------------------------------------------------------------- | ------- |
| Programming Language | Python 3              | Bahasa utama untuk membangun aplikasi CLI                            | Planned |
| CLI                  | argparse              | Mengelola subcommand dan argumen di terminal                         | Planned |
| File Handling        | pathlib, shutil       | Membaca isi folder dan memindahkan file                              | Planned |
| Data Storage         | JSON                  | Menyimpan riwayat operasi dan aturan kategori                        | Planned |
| Packaging            | pyproject.toml (pip)  | Mengemas aplikasi agar dapat dipasang dan dipanggil lewat `tidy`     | Planned |
| Testing              | pytest                | Menjalankan pengujian otomatis menggunakan folder sementara          | Planned |

## 5. Development Tools

| No. | Tools                     | Purpose                                                          | Status  |
| --- | ------------------------- | ---------------------------------------------------------------- | ------- |
| 1   | Visual Studio Code        | Editor untuk menulis kode dan dokumentasi                        | Planned |
| 2   | Terminal (PowerShell/CMD) | Menjalankan perintah CLI dan pengujian                           | Planned |
| 3   | Git dan GitHub            | Mengelola versi kode dan mencatat progres SDLC                   | Planned |
| 4   | pip / venv                | Mengelola environment lokal dan instalasi paket (`pytest`, dll.) | Planned |

## 6. Data Storage Requirements

| No. | Requirements          | Description                                                                         | Status  |
| --- | --------------------- | ----------------------------------------------------------------------------------- | ------- |
| 1   | Riwayat Operasi       | Setiap pemindahan file dicatat (lokasi asal, lokasi tujuan, waktu) di `history.json` | Planned |
| 2   | Aturan Kategori       | Pemetaan ekstensi ke nama folder kategori disimpan di `rules.json`                  | Planned |
| 3   | Data Undo             | Data sesi di `history.json` dipakai untuk mengembalikan file ke lokasi asal         | Planned |
| 4   | Format Data           | File JSON memakai format yang rapi agar mudah dibaca dan diedit manual              | Planned |
| 5   | Penanganan File Rusak | Jika file JSON kosong atau formatnya rusak, aplikasi memberi pesan dan tidak crash  | Planned |

## 7. Project Environment

| No. | Requirements     | Description  | Status  |
| --- | ---------------- | ------------ | ------- |
| 1   | Operating System | Windows      | Planned |
| 2   | Python Version   | Python 3.10+ | Planned |