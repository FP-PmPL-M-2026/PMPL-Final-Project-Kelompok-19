"""Unit test untuk modul `tidy.scanner`."""

import pytest

from tidy.scanner import scan_directory


def test_scan_directory_one_level_only(tmp_path):
    """TC-S01: Hanya file di level utama yang diambil, subfolder diabaikan."""
    (tmp_path / "foto.jpg").write_text("img", encoding="utf-8")
    (tmp_path / "catatan.txt").write_text("txt", encoding="utf-8")
    subfolder = tmp_path / "FolderLain"
    subfolder.mkdir()
    (subfolder / "tersembunyi.pdf").write_text("pdf", encoding="utf-8")

    files = scan_directory(tmp_path)
    names = [f.name for f in files]

    assert names == ["catatan.txt", "foto.jpg"]


def test_scan_directory_empty(tmp_path):
    """TC-S02: Folder kosong mengembalikan list kosong."""
    assert scan_directory(tmp_path) == []


def test_scan_directory_invalid_path(tmp_path):
    """TC-S03: Path tidak ada atau berupa file memicu error yang jelas."""
    with pytest.raises(FileNotFoundError):
        scan_directory(tmp_path / "tidak_ada")

    file_biasa = tmp_path / "file.txt"
    file_biasa.write_text("isi", encoding="utf-8")
    with pytest.raises(NotADirectoryError):
        scan_directory(file_biasa)
