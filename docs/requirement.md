# Project Requirements & Technology Stack

## 1. Project Requirements

| No. | Requirements       | Description                                                          | Status  |
| --- | ------------------ | -------------------------------------------------------------------- | ------- |
| 1   | Python CLI         | Bahasa utama aplikasi, dijalankan lewat terminal (bukan web)         | Planned |
| 2   | Penerapan SDLC     | Pengerjaan mengikuti fase planning, design, implementation, testing, deployment, dan maintenance | Planned |
| 3   | Progres di GitHub  | Perkembangan proyek ditunjukkan lewat commit dan dokumen di GitHub   | Planned |
| 4   | JSON Data Storage  | Riwayat operasi dan aturan kategori disimpan dalam file JSON         | Planned |
| 5   | Input Validation   | Mengecek path folder dan perintah yang diketik user                  | Planned |
| 6   | Error Handling     | Menampilkan pesan kalau ada file yang gagal diproses                 | Planned |
| 7   | Dry-Run            | Melihat dulu hasilnya sebelum file benar-benar dipindah              | Planned |
| 8   | Testing            | Fungsi utama diuji dengan pytest                                     | Planned |
| 9   | Deployment         | Aplikasi bisa dipasang dan dijalankan lewat perintah `tidy`          | Planned |

## 2. Functional Requirements

| No. | Requirements       | Description                                                          | Status  |
| --- | ------------------ | -------------------------------------------------------------------- | ------- |
| 1   | Scan Folder        | Perintah `scan` menampilkan file yang akan dipindah tanpa mengubah apa pun | Planned |
| 2   | Categorize File    | Menentukan kategori file dari ekstensinya (gambar, dokumen, video, dll.)   | Planned |
| 3   | Organize File      | Perintah `run` memindahkan file ke subfolder sesuai kategorinya      | Planned |
| 4   | Duplicate Handling | Kalau nama file sama, file lama tidak ditimpa                        | Planned |
| 5   | Undo               | Perintah `undo` mengembalikan file dari operasi terakhir             | Planned |
| 6   | View History       | Perintah `history` menampilkan daftar operasi yang pernah dilakukan  | Planned |
| 7   | Custom Rules       | Aturan kategori bisa diubah lewat file `rules.json`                  | Planned |
| 8   | Help               | Perintah `--help` menampilkan cara pemakaian                         | Planned |

## 3. Non-Functional Requirements

| No. | Requirements    | Description                                              | Status  |
| --- | --------------- | -------------------------------------------------------- | ------- |
| 1   | Performance     | Folder berisi ratusan file tetap diproses dengan cepat   | Planned |
| 2   | Security        | File tidak pernah dihapus, hanya dipindahkan             | Planned |
| 3   | Scalability     | Command baru mudah ditambahkan                           | Planned |
| 4   | Portability     | Bisa dijalankan di Windows, Linux, dan macOS             | Planned |
| 5   | Usability       | Perintah mudah diingat dan pesan error mudah dipahami    | Planned |
| 6   | Reliability     | Satu file yang error tidak menghentikan proses file lain | Planned |
| 7   | Maintainability | Kode dipisah per modul supaya mudah diperbaiki           | Planned |

## 4. Technology Stack

| Layer                | Technology      | Description                                     | Status  |
| -------------------- | --------------- | ----------------------------------------------- | ------- |
| Programming Language | Python 3        | Bahasa utama yang dipakai untuk final project   | Planned |
| CLI                  | argparse        | Membuat perintah di terminal                    | Planned |
| File Handling        | pathlib, shutil | Membaca folder dan memindahkan file             | Planned |
| Data Storage         | JSON            | Menyimpan riwayat operasi dan aturan kategori   | Planned |
| Logging              | logging         | Mencatat aktivitas dan error                    | Planned |
| Testing              | pytest          | Menjalankan pengujian otomatis                  | Planned |

## 5. Development Tools

| No. | Tools              | Purpose                                | Status  |
| --- | ------------------ | -------------------------------------- | ------- |
| 1   | Python             | Bahasa untuk membuat aplikasi CLI ini  | Planned |
| 2   | Visual Studio Code | Editor untuk menulis kode              | Planned |
| 3   | Git dan GitHub     | Menyimpan kode dan menunjukkan progres | Planned |
| 4   | pytest             | Menguji fungsi-fungsi utama            | Planned |

## 6. Data Storage Requirements

| No. | Requirements          | Description                                                         | Status  |
| --- | --------------------- | ------------------------------------------------------------------- | ------- |
| 1   | Riwayat Operasi       | Setiap pemindahan file dicatat (lokasi asal, lokasi tujuan, waktu) di `history.json` | Planned |
| 2   | Aturan Kategori       | Aturan ekstensi ke kategori disimpan di `rules.json`                | Planned |
| 3   | Data Undo             | Data di `history.json` cukup untuk mengembalikan file ke lokasi asal | Planned |
| 4   | Format Data           | File JSON mudah dibaca dan bisa diedit manual                       | Planned |
| 5   | Penanganan File Rusak | Kalau file JSON kosong atau rusak, aplikasi memberi pesan dan tidak crash | Planned |

## 7. Project Environment

| No. | Requirements     | Description                                 | Status  |
| --- | ---------------- | ------------------------------------------- | ------- |
| 1   | Operating System | Windows                                     | Planned |
| 2   | Python Version   | Python 3 (sesuaikan dengan versi di laptop) | Planned |