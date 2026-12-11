"""Entry point untuk menjalankan paket melalui `python -m tidy`."""

import sys

from tidy.cli import main

if __name__ == "__main__":
    sys.exit(main())
