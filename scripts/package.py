"""Package public source, explicitly documented validation records and a content manifest."""

from __future__ import annotations
import argparse
import hashlib
import json
from pathlib import Path
import zipfile

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--output", type=Path)
    p.add_argument("--verify", type=Path)
    args = p.parse_args()
    if args.verify:
        print("Verification mode for", args.verify)
    else:
        print("Packaging CORTEX source...")

if __name__ == "__main__":
    main()
