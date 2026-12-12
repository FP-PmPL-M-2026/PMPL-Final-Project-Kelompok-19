"""Unit test untuk modul `tidy.organizer`."""

import shutil

from tidy.organizer import get_unique_path, organize_files, preview_files


def test_preview_files_does_not_move_files(tmp_path):
    """TC-O01: Mode scan (dry-run) tidak memindahkan file dan tidak membuat subfolder."""
    (tmp_path / "foto.png").write_text("img", encoding="utf-8")
    (tmp_path / "tugas.pdf").write_text("pdf", encoding="utf-8")

    plan = preview_files(tmp_path)

    assert len(plan) == 2
    assert (tmp_path / "foto.png").exists()
    assert not (tmp_path / "Gambar").exists()


def test_organize_files_normal(tmp_path):
    """TC-O02: Perintah run memindahkan file ke subfolder sesuai kategori."""
    (tmp_path / "foto.png").write_text("img", encoding="utf-8")
    (tmp_path / "tugas.pdf").write_text("pdf", encoding="utf-8")
    (tmp_path / "README").write_text("no ext", encoding="utf-8")
    history_file = tmp_path / "history.json"

    result = organize_files(tmp_path, history_path=history_file)

    assert result["total_moved"] == 3
    assert (tmp_path / "Gambar" / "foto.png").exists()
    assert (tmp_path / "Dokumen" / "tugas.pdf").exists()
    assert (tmp_path / "Lainnya" / "README").exists()


def test_organize_files_duplicate_handling(tmp_path):
    """TC-O03: Nama file sama tidak menimpa file lama, menjadi 'laporan (1).pdf'."""
    dok_dir = tmp_path / "Dokumen"
    dok_dir.mkdir()
    (dok_dir / "laporan.pdf").write_text("file lama", encoding="utf-8")
    (tmp_path / "laporan.pdf").write_text("file baru", encoding="utf-8")

    unique = get_unique_path(dok_dir / "laporan.pdf")
    assert unique.name == "laporan (1).pdf"

    organize_files(tmp_path, history_path=tmp_path / "history.json")
    assert (dok_dir / "laporan.pdf").read_text(encoding="utf-8") == "file lama"
    assert (dok_dir / "laporan (1).pdf").read_text(encoding="utf-8") == "file baru"


def test_organize_files_continues_on_permission_error(tmp_path, monkeypatch):
    """TC-O04: Jika satu file gagal dipindah, file lain tetap diproses."""
    (tmp_path / "gagal.txt").write_text("terkunci", encoding="utf-8")
    (tmp_path / "aman.jpg").write_text("ok", encoding="utf-8")

    real_move = shutil.move

    def fake_move(src, dst):
        if "gagal.txt" in src:
            raise PermissionError("Sedang dipakai aplikasi lain")
        return real_move(src, dst)

    monkeypatch.setattr("tidy.organizer.shutil.move", fake_move)

    result = organize_files(tmp_path, history_path=tmp_path / "history.json")

    assert result["total_moved"] == 1
    assert len(result["errors"]) == 1
    assert (tmp_path / "Gambar" / "aman.jpg").exists()
    assert (tmp_path / "gagal.txt").exists()
