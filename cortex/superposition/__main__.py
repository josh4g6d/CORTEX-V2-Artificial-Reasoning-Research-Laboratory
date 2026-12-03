"""CLI entry for toy superposition experiments."""

from __future__ import annotations
import argparse
from .study import matched_study, summarize_runs

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--steps", type=int, default=50)
    p.add_argument("--seeds", type=int, nargs="+", default=[11, 23])
    args = p.parse_args()
    results = matched_study(steps=args.steps, seeds=args.seeds)
    print(summarize_runs(results))

if __name__ == "__main__":
    main()
