"""Modul pengelolaan riwayat eksekusi (history.json) dan fitur pembatalan (undo)."""

from datetime import datetime
import json
from pathlib import Path
import shutil
from typing import Any


DEFAULT_HISTORY_PATH = Path("history.json")


def load_history(history_path: Path | str = DEFAULT_HISTORY_PATH) -> list[dict[str, Any]]:
    """Membaca seluruh daftar sesi dari history.json."""
    path = Path(history_path)
    if not path.exists():
        return []

    try:
        content = path.read_text(encoding="utf-8").strip()
        if not content:
            return []
        data = json.loads(content)
        return data if isinstance(data, list) else []
    except (json.JSONDecodeError, OSError):
        return []


def save_history(
    sessions: list[dict[str, Any]],
    history_path: Path | str = DEFAULT_HISTORY_PATH,
) -> None:
    """Menyimpan daftar sesi ke file history.json."""
    path = Path(history_path)
    path.write_text(
        json.dumps(sessions, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )


def record_session(
    target_folder: Path | str,
    moves: list[dict[str, str]],
    history_path: Path | str = DEFAULT_HISTORY_PATH,
) -> dict[str, Any] | None:
    """Mencatat sesi pemindahan file baru ke history.json."""
    if not moves:
        return None

    now = datetime.now()
    session: dict[str, Any] = {
        "session_id": now.strftime("%Y%m%d-%H%M%S"),
        "timestamp": now.strftime("%Y-%m-%d %H:%M:%S"),
        "target_folder": Path(target_folder).resolve().as_posix(),
        "total_moved": len(moves),
        "moves": moves,
    }

    sessions = load_history(history_path)
    sessions.append(session)
    save_history(sessions, history_path)
    return session


def get_history(history_path: Path | str = DEFAULT_HISTORY_PATH) -> list[dict[str, Any]]:
    """Mengembalikan seluruh riwayat sesi eksekusi."""
    return load_history(history_path)


def undo_last_session(
    history_path: Path | str = DEFAULT_HISTORY_PATH,
) -> dict[str, Any]:
    """Mengembalikan file pada sesi terakhir ke lokasi asal."""
    sessions = load_history(history_path)
    if not sessions:
        return {
            "status": "empty",
            "message": "Tidak ada riwayat eksekusi yang dapat dibatalkan.",
            "restored": 0,
            "missing": [],
            "errors": [],
        }

    last_session = sessions[-1]
    moves = last_session.get("moves", [])
    restored_count = 0
    missing_files: list[str] = []
    errors: list[str] = []
    checked_dirs: set[Path] = set()

    for item in reversed(moves):
        source = Path(item["source"])
        destination = Path(item["destination"])
        checked_dirs.add(destination.parent)

        if not destination.exists():
            missing_files.append(destination.name)
            continue

        try:
            source.parent.mkdir(parents=True, exist_ok=True)
            shutil.move(str(destination), str(source))
            restored_count += 1
        except OSError as exc:
            errors.append(f"{destination.name}: {exc}")

    # Hapus subfolder kategori apabila sudah kosong setelah file dikembalikan
    for folder in sorted(checked_dirs, key=lambda p: len(p.parts), reverse=True):
        try:
            if folder.exists() and folder.is_dir() and not any(folder.iterdir()):
                folder.rmdir()
        except OSError:
            pass

    sessions.pop()
    save_history(sessions, history_path)

    return {
        "status": "ok",
        "session_id": last_session.get("session_id", "-"),
        "restored": restored_count,
        "missing": missing_files,
        "errors": errors,
    }