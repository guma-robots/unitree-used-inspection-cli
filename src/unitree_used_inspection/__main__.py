"""Module entry point for `python -m unitree_used_inspection`."""

import sys

from .cli import main

if __name__ == "__main__":
    sys.exit(main())
