"""Logika pratinjau (scan), pencegahan konflik nama, dan pemindahan file (run)."""

from __future__ import annotations

from pathlib import Path
import shutil
from typing import Any

from tidy.history import DEFAULT_HISTORY_PATH, record_session
from tidy.rules import load_rules, resolve_category
from tidy.scanner import scan_directory


def get_unique_path(destination: Path) -> Path:
    """Hasilkan path tujuan unik apabila nama file sudah ada di folder tujuan."""
    if not destination.exists():
        return destination

    stem = destination.stem
    suffix = destination.suffix
    parent = destination.parent
    counter = 1

    while True:
        candidate = parent / f"{stem} ({counter}){suffix}"
        if not candidate.exists():
            return candidate
        counter += 1


def preview_files(
    folder_path: Path | str,
    rules_path: Path | str | None = None,
) -> list[dict[str, str]]:
    """Simulasikan pengelompokan file (dry-run) tanpa memindahkan file fisik."""
    target = Path(folder_path).expanduser().resolve()
    files = scan_directory(target)
    rules = load_rules(rules_path)

    plan: list[dict[str, str]] = []
    for file_path in files:
        # Abaikan file konfigurasi/log bawaan TidyCLI jika berada di folder target
        if file_path.name in {"rules.json", "history.json"}:
            continue

        category = resolve_category(file_path.suffix, rules)
        dest_dir = target / category
        dest_file = get_unique_path(dest_dir / file_path.name)

        plan.append(
            {
                "file_name": file_path.name,
                "category": category,
                "source": file_path.as_posix(),
                "destination": dest_file.as_posix(),
            }
        )
    return plan


def organize_files(
    folder_path: Path | str,
    rules_path: Path | str | None = None,
    history_path: Path | str = DEFAULT_HISTORY_PATH,
) -> dict[str, Any]:
    """Pindahkan file ke subfolder kategori dan catat sesi ke history.json."""
    target = Path(folder_path).expanduser().resolve()
    files = scan_directory(target)
    rules = load_rules(rules_path)

    moved_records: list[dict[str, str]] = []
    errors: list[str] = []

    for file_path in files:
        if file_path.name in {"rules.json", "history.json"}:
            continue

        category = resolve_category(file_path.suffix, rules)
        dest_dir = target / category
        dest_file = get_unique_path(dest_dir / file_path.name)

        try:
            dest_dir.mkdir(parents=True, exist_ok=True)
            shutil.move(str(file_path), str(dest_file))
            moved_records.append(
                {
                    "source": file_path.as_posix(),
                    "destination": dest_file.as_posix(),
                }
            )
        except OSError as exc:
            errors.append(f"{file_path.name}: {exc}")

    session = record_session(target, moved_records, history_path) if moved_records else None

    return {
        "target_folder": target.as_posix(),
        "total_moved": len(moved_records),
        "moves": moved_records,
        "errors": errors,
        "session_id": session["session_id"] if session else None,
    }