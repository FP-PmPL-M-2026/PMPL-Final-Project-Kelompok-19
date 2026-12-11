"""Pengelolaan aturan kategori ekstensi file dari `rules.json`."""

from __future__ import annotations

import json
import sys
from pathlib import Path

DEFAULT_CATEGORY = "Lainnya"

DEFAULT_RULES: dict[str, list[str]] = {
    "Gambar": [".jpg", ".jpeg", ".png", ".gif", ".svg", ".webp"],
    "Dokumen": [".pdf", ".doc", ".docx", ".xls", ".xlsx", ".ppt", ".pptx", ".txt", ".md"],
    "Video": [".mp4", ".mkv", ".avi", ".mov"],
    "Audio": [".mp3", ".wav", ".flac", ".aac"],
    "Arsip": [".zip", ".rar", ".7z", ".tar", ".gz"],
    "Aplikasi": [".exe", ".msi", ".bat", ".sh"],
}


def _copy_default_rules() -> dict[str, list[str]]:
    """Kembalikan salinan aturan default agar tidak termodifikasi di memori."""
    return {category: list(exts) for category, exts in DEFAULT_RULES.items()}


def _normalize_extension(ext: str) -> str:
    """Normalisasi ekstensi menjadi huruf kecil dengan awalan titik."""
    cleaned = ext.strip().lower()
    if not cleaned:
        return ""
    return cleaned if cleaned.startswith(".") else f".{cleaned}"


def _resolve_rules_path(rules_path: Path | str | None) -> Path:
    """Tentukan lokasi file `rules.json` yang digunakan."""
    if rules_path is not None:
        return Path(rules_path)
    cwd_rules = Path.cwd() / "rules.json"
    if cwd_rules.exists():
        return cwd_rules
    package_root_rules = Path(__file__).resolve().parents[2] / "rules.json"
    if package_root_rules.exists():
        return package_root_rules
    return cwd_rules


def _validate_rules_schema(data: object) -> dict[str, list[str]]:
    """Validasi dan normalisasi struktur dictionary aturan kategori."""
    if not isinstance(data, dict) or not data:
        raise ValueError("Struktur JSON aturan harus berupa objek tidak kosong.")

    normalized: dict[str, list[str]] = {}
    for category, extensions in data.items():
        if not isinstance(category, str) or not category.strip():
            raise ValueError("Nama kategori harus berupa teks tidak kosong.")
        if not isinstance(extensions, list):
            raise ValueError(f"Daftar ekstensi untuk '{category}' harus berupa list.")

        clean_exts: list[str] = []
        for ext in extensions:
            if not isinstance(ext, str):
                raise ValueError(f"Ekstensi pada kategori '{category}' harus berupa teks.")
            norm_ext = _normalize_extension(ext)
            if norm_ext and norm_ext not in clean_exts:
                clean_exts.append(norm_ext)
        normalized[category.strip()] = clean_exts
    return normalized


def load_rules(rules_path: Path | str | None = None) -> dict[str, list[str]]:
    """Muat aturan kategori dari file JSON; gunakan default jika file hilang atau rusak."""
    target = _resolve_rules_path(rules_path)
    if not target.exists():
        if rules_path is not None:
            print(
                f"Peringatan: File '{target}' tidak ditemukan. Menggunakan aturan default.",
                file=sys.stderr,
            )
        return _copy_default_rules()

    try:
        raw_text = target.read_text(encoding="utf-8").strip()
        if not raw_text:
            raise ValueError("File JSON kosong.")
        data = json.loads(raw_text)
        return _validate_rules_schema(data)
    except (OSError, json.JSONDecodeError, ValueError) as exc:
        print(
            f"Peringatan: Gagal membaca '{target}' ({exc}). Menggunakan aturan default.",
            file=sys.stderr,
        )
        return _copy_default_rules()


def resolve_category(
    extension: str,
    rules: dict[str, list[str]] | None = None,
) -> str:
    """Tentukan nama folder kategori dari ekstensi file, fallback ke `Lainnya`."""
    norm_ext = _normalize_extension(extension)
    if not norm_ext:
        return DEFAULT_CATEGORY

    active_rules = rules if rules is not None else load_rules()
    for category, extensions in active_rules.items():
        if norm_ext in (_normalize_extension(item) for item in extensions):
            return category
    return DEFAULT_CATEGORY


def add_rule(
    category: str,
    extension: str,
    rules_path: Path | str | None = None,
) -> dict[str, list[str]]:
    """Tambahkan pemetaan ekstensi ke kategori tertentu dan simpan ke `rules.json`."""
    clean_category = category.strip()
    if not clean_category:
        raise ValueError("Nama kategori tidak boleh kosong.")

    norm_ext = _normalize_extension(extension)
    if not norm_ext:
        raise ValueError("Ekstensi file tidak boleh kosong.")

    target = _resolve_rules_path(rules_path)
    rules = load_rules(target) if target.exists() else _copy_default_rules()

    existing = rules.setdefault(clean_category, [])
    if norm_ext not in existing:
        existing.append(norm_ext)

    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(rules, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return rules
