"""Unit test untuk modul `tidy.rules`."""

import json

from tidy.rules import (
    DEFAULT_CATEGORY,
    DEFAULT_RULES,
    add_rule,
    load_rules,
    resolve_category,
)


def test_load_rules_valid(tmp_path):
    """TC-R01: Membaca file rules.json yang valid."""
    rules_file = tmp_path / "rules.json"
    rules_file.write_text(json.dumps({"Kode": [".py", ".js"]}), encoding="utf-8")

    result = load_rules(rules_file)
    assert result == {"Kode": [".py", ".js"]}


def test_resolve_category_known_and_case_insensitive():
    """TC-R02: Ekstensi huruf besar/kecil tetap dikenali."""
    assert resolve_category(".pdf", DEFAULT_RULES) == "Dokumen"
    assert resolve_category(".JPG", DEFAULT_RULES) == "Gambar"


def test_resolve_category_unknown_and_no_extension():
    """TC-R03: Ekstensi asing atau tanpa ekstensi masuk ke kategori Lainnya."""
    assert resolve_category(".xyz", DEFAULT_RULES) == DEFAULT_CATEGORY
    assert resolve_category("", DEFAULT_RULES) == DEFAULT_CATEGORY


def test_load_rules_corrupt_or_empty_fallback(tmp_path, capsys):
    """TC-R04: JSON rusak tidak crash, kembali ke default dan cetak peringatan."""
    corrupt_file = tmp_path / "rules.json"
    corrupt_file.write_text("{bukan json valid", encoding="utf-8")

    result = load_rules(corrupt_file)
    captured = capsys.readouterr()

    assert result == DEFAULT_RULES
    assert "Peringatan" in captured.err


def test_add_rule_saves_new_extension(tmp_path):
    """Menambahkan aturan ekstensi baru ke file rules.json."""
    rules_file = tmp_path / "rules.json"
    updated = add_rule("Data", "csv", rules_file)

    assert ".csv" in updated["Data"]
    assert rules_file.exists()
