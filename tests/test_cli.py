"""Unit test untuk modul `tidy.cli`."""

import pytest

from tidy.cli import main


def test_cli_help(capsys):
    """TC-C01: tidy --help menampilkan daftar perintah lalu keluar dengan kode 0."""
    with pytest.raises(SystemExit) as exc:
        main(["--help"])

    assert exc.value.code == 0
    out = capsys.readouterr().out
    assert "scan" in out and "run" in out and "undo" in out


def test_cli_scan_missing_argument():
    """TC-C02: tidy scan tanpa folder memicu error argumen (exit code 2)."""
    with pytest.raises(SystemExit) as exc:
        main(["scan"])

    assert exc.value.code == 2


def test_cli_end_to_end_flow(tmp_path, capsys):
    """TC-C03: Alur lengkap scan -> run -> history -> undo."""
    (tmp_path / "musik.mp3").write_text("audio", encoding="utf-8")
    history_file = tmp_path / "history.json"

    assert main(["scan", str(tmp_path)]) == 0
    assert main(["run", str(tmp_path), "--history-file", str(history_file)]) == 0
    assert (tmp_path / "Audio" / "musik.mp3").exists()

    assert main(["history", "--history-file", str(history_file)]) == 0
    assert "1 file" in capsys.readouterr().out

    assert main(["undo", "--history-file", str(history_file)]) == 0
    assert (tmp_path / "musik.mp3").exists()


def test_cli_rules_add(tmp_path):
    """Menambahkan aturan ekstensi lewat subcommand `tidy rules --add`."""
    rules_file = tmp_path / "rules.json"
    assert main(["rules", "--rules", str(rules_file), "--add", "Desain", ".fig"]) == 0
    assert ".fig" in rules_file.read_text(encoding="utf-8")
