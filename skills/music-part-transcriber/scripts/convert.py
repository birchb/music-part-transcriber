"""Portable entrypoint for the attributed local adapter."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "vendor"))
from ly_to_musicxml.cli import main
if __name__ == "__main__":
    raise SystemExit(main())
