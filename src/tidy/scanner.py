"""Pemindaian direktori satu level (non-rekursif) untuk TidyCLI."""

from __future__ import annotations

from pathlib import Path


def scan_directory(folder_path: Path | str) -> list[Path]:
    """Kembalikan daftar file di level utama `folder_path` secara terurut."""
    target = Path(folder_path).expanduser()

    if not target.exists():
        raise FileNotFoundError(f"Folder target tidak ditemukan: '{target}'")
    if not target.is_dir():
        raise NotADirectoryError(f"Path target bukan sebuah folder: '{target}'")

    files = [entry for entry in target.iterdir() if entry.is_file()]
    files.sort(key=lambda item: item.name.lower())
    return files
