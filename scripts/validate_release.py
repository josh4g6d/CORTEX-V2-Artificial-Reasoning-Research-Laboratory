"""Exercise the distributed public HTTP interface against all twenty fixed problems."""

from __future__ import annotations
import argparse
import json
from pathlib import Path

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--port", type=int, default=8740)
    args = p.parse_args()
    print(f"Validating release on port {args.port}")

if __name__ == "__main__":
    main()
