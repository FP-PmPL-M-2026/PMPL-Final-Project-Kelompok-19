"""Antarmuka Command Line Interface (CLI) untuk TidyCLI."""

from __future__ import annotations

import argparse
from pathlib import Path
import sys
from typing import Sequence

from tidy import __version__
from tidy.history import DEFAULT_HISTORY_PATH, get_history, undo_last_session
from tidy.organizer import organize_files, preview_files
from tidy.rules import add_rule, load_rules


def create_parser() -> argparse.ArgumentParser:
    """Buat dan konfigurasi argument parser untuk perintah TidyCLI."""
    parser = argparse.ArgumentParser(
        prog="tidy",
        description="TidyCLI - Aplikasi CLI untuk merapikan file folder berdasarkan ekstensi.",
    )
    parser.add_argument(
        "-v",
        "--version",
        action="version",
        version=f"%(prog)s {__version__}",
    )

    subparsers = parser.add_subparsers(dest="command", required=True)

    # Subcommand: scan
    scan_parser = subparsers.add_parser(
        "scan",
        help="Pratinjau daftar file yang akan dipindahkan tanpa mengubah isi folder (dry-run).",
    )
    scan_parser.add_argument("folder", help="Path folder target yang akan dipindai.")
    scan_parser.add_argument(
        "--rules",
        default=None,
        help="Path kustom ke file rules.json (opsional).",
    )

    # Subcommand: run
    run_parser = subparsers.add_parser(
        "run",
        help="Rapikan dan pindahkan file ke subfolder kategori sesuai ekstensi.",
    )
    run_parser.add_argument("folder", help="Path folder target yang akan dirapikan.")
    run_parser.add_argument(
        "--rules",
        default=None,
        help="Path kustom ke file rules.json (opsional).",
    )
    run_parser.add_argument(
        "--history-file",
        default=str(DEFAULT_HISTORY_PATH),
        help="Path kustom ke file history.json (opsional).",
    )

    # Subcommand: undo
    undo_parser = subparsers.add_parser(
        "undo",
        help="Batalkan operasi pemindahan file pada sesi terakhir.",
    )
    undo_parser.add_argument(
        "--history-file",
        default=str(DEFAULT_HISTORY_PATH),
        help="Path kustom ke file history.json (opsional).",
    )

    # Subcommand: history
    history_parser = subparsers.add_parser(
        "history",
        help="Tampilkan log riwayat sesi eksekusi TidyCLI.",
    )
    history_parser.add_argument(
        "--history-file",
        default=str(DEFAULT_HISTORY_PATH),
        help="Path kustom ke file history.json (opsional).",
    )

    # Subcommand: rules
    rules_parser = subparsers.add_parser(
        "rules",
        help="Lihat atau tambahkan aturan kategori ekstensi di rules.json.",
    )
    rules_parser.add_argument(
        "--add",
        nargs=2,
        metavar=("KATEGORI", "EKSTENSI"),
        help="Tambahkan aturan baru, contoh: tidy rules --add Dokumen .csv",
    )
    rules_parser.add_argument(
        "--rules",
        default=None,
        help="Path kustom ke file rules.json (opsional).",
    )

    return parser


def main(argv: Sequence[str] | None = None) -> int:
    """Entry point utama eksekusi CLI TidyCLI."""
    parser = create_parser()
    args = parser.parse_args(argv)

    try:
        if args.command == "scan":
            plan = preview_files(args.folder, rules_path=args.rules)
            if not plan:
                print("Tidak ada file yang perlu dirapikan pada folder tersebut.")
                return 0

            print(f"Pratinjau pemindahan ({len(plan)} file):")
            for item in plan:
                dest_name = Path(item["destination"]).name
                print(f"  - {item['file_name']} -> {item['category']}/{dest_name}")
            return 0

        if args.command == "run":
            result = organize_files(
                args.folder,
                rules_path=args.rules,
                history_path=args.history_file,
            )
            if result["total_moved"] == 0 and not result["errors"]:
                print("Folder sudah rapi atau tidak ada file untuk dipindahkan.")
                return 0

            print(f"Berhasil memindahkan {result['total_moved']} file:")
            for move in result["moves"]:
                src_name = Path(move["source"]).name
                dest_path = Path(move["destination"])
                print(f"  - {src_name} -> {dest_path.parent.name}/{dest_path.name}")

            if result["errors"]:
                print("\nPeringatan (beberapa file gagal dipindahkan):", file=sys.stderr)
                for err in result["errors"]:
                    print(f"  * {err}", file=sys.stderr)
            return 0

        if args.command == "undo":
            outcome = undo_last_session(history_path=args.history_file)
            if outcome["status"] == "empty":
                print(outcome["message"])
                return 0

            print(
                f"Undo sesi {outcome['session_id']} selesai: "
                f"{outcome['restored']} file dikembalikan ke lokasi asal."
            )
            if outcome["missing"]:
                print("File tidak ditemukan saat undo:", file=sys.stderr)
                for name in outcome["missing"]:
                    print(f"  * {name}", file=sys.stderr)
            if outcome["errors"]:
                print("Error saat mengembalikan file:", file=sys.stderr)
                for err in outcome["errors"]:
                    print(f"  * {err}", file=sys.stderr)
            return 0

        if args.command == "history":
            sessions = get_history(history_path=args.history_file)
            if not sessions:
                print("Belum ada riwayat eksekusi.")
                return 0

            print(f"Riwayat Eksekusi ({len(sessions)} sesi):")
            for sess in sessions:
                print(
                    f"  - [{sess.get('session_id')}] {sess.get('timestamp')} | "
                    f"{sess.get('target_folder')} ({sess.get('total_moved')} file)"
                )
            return 0

        if args.command == "rules":
            if args.add:
                category, ext = args.add
                updated = add_rule(category, ext, rules_path=args.rules)
                print(f"Aturan ditambahkan: '{ext}' -> kategori '{category}'.")
                print(f"Daftar ekstensi '{category}': {', '.join(updated[category.strip()])}")
                return 0

            current_rules = load_rules(rules_path=args.rules)
            print("Aturan Kategori Aktif:")
            for category, exts in current_rules.items():
                print(f"  - {category}: {', '.join(exts)}")
            return 0

    except (FileNotFoundError, NotADirectoryError, ValueError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())