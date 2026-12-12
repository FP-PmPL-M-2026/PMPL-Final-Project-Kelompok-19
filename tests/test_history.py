"""Unit test untuk modul `tidy.history`."""

from tidy.history import get_history, record_session, undo_last_session
from tidy.organizer import organize_files


def test_record_and_get_history(tmp_path):
    """TC-H01 & TC-H02: Mencatat dan membaca sesi ke history.json."""
    history_file = tmp_path / "history.json"
    moves = [
        {
            "source": str(tmp_path / "a.txt"),
            "destination": str(tmp_path / "Dokumen" / "a.txt"),
        }
    ]

    session = record_session(tmp_path, moves, history_path=history_file)
    sessions = get_history(history_file)

    assert session is not None
    assert len(sessions) == 1
    assert sessions[0]["total_moved"] == 1


def test_undo_last_session_restores_and_cleans_empty_dir(tmp_path):
    """TC-H03: Undo mengembalikan file ke lokasi asal dan menghapus subfolder kosong."""
    (tmp_path / "catatan.txt").write_text("isi", encoding="utf-8")
    history_file = tmp_path / "history.json"

    organize_files(tmp_path, history_path=history_file)
    assert (tmp_path / "Dokumen" / "catatan.txt").exists()

    outcome = undo_last_session(history_path=history_file)

    assert outcome["status"] == "ok"
    assert outcome["restored"] == 1
    assert (tmp_path / "catatan.txt").exists()
    assert not (tmp_path / "Dokumen").exists()
    assert get_history(history_file) == []


def test_undo_when_empty_or_corrupt_json(tmp_path):
    """TC-H04: File history.json tidak ada atau rusak tidak membuat crash."""
    missing_hist = tmp_path / "tidak_ada.json"
    assert undo_last_session(missing_hist)["status"] == "empty"

    corrupt_hist = tmp_path / "rusak.json"
    corrupt_hist.write_text("{rusak", encoding="utf-8")
    assert undo_last_session(corrupt_hist)["status"] == "empty"


def test_undo_when_one_moved_file_missing(tmp_path):
    """TC-H05: Jika satu file tujuan hilang, file lain tetap dikembalikan."""
    (tmp_path / "a.txt").write_text("a", encoding="utf-8")
    (tmp_path / "b.jpg").write_text("b", encoding="utf-8")
    history_file = tmp_path / "history.json"

    organize_files(tmp_path, history_path=history_file)
    (tmp_path / "Dokumen" / "a.txt").unlink()

    outcome = undo_last_session(history_path=history_file)

    assert outcome["restored"] == 1
    assert outcome["missing"] == ["a.txt"]
    assert (tmp_path / "b.jpg").exists()
