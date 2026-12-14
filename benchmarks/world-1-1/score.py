"""Audit the archived score inputs and print the basic and frozen-rule results."""
import argparse
import csv
from collections import defaultdict
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path
from statistics import mean

WORLD = {"1-1": (40, 3161, 1600), "1-2": (40, 2920, 1800)}
EVAL_WARMUPS = {
    "1-1": {"s1": "11", "s2": "29", "s3": "47"},
    "1-2": {"s1": "13", "s2": "37"},
}
CENT = Decimal("0.01")


def rounded(value):
    return value.quantize(CENT, rounding=ROUND_HALF_UP)


def possible_scores(row):
    start, flag, reference_ticks = WORLD[row["world"]]
    if row["cleared"] == "false":
        progress = Decimal(int(row["furthest_x"]) - start) / (flag - start)
        return {min(Decimal("69.90"), max(Decimal(0), rounded(70 * progress)))}
    if row["cleared"] != "true":
        raise ValueError("Missing clear status")
    ticks = int(row["final_tick"])
    if ticks <= 0:
        raise ValueError("Invalid finish tick")
    speed = rounded(15 * min(Decimal(1), Decimal(reference_ticks) / ticks))
    # Damage and final power were not separately archived for the clears.
    return {80 + speed + bonus for bonus in map(Decimal, ("1.5", "3.5", "5"))}


def print_progress_bands(groups):
    start, flag, _ = WORLD["1-1"]
    span = flag - start
    panel = []
    for (tier, model, phase, _, world), runs in groups.items():
        if (tier, phase, world) != ("basic", "evaluation", "1-1"):
            continue
        distance = sum(min(span, max(0, x - start)) for _, _, _, x in runs)
        total = span * len(runs)
        band = min(4, 1 + 4 * distance // total)
        progress_pct = rounded(Decimal(100 * distance) / total)
        scores = [score for _, score, _, _ in sorted(runs)]
        clears = sum(clear for _, _, clear, _ in runs)
        panel.append((-band, model, progress_pct, rounded(mean(scores)), *scores, f"{clears}/{len(runs)}"))
    print("band", "model", "mean_progress_pct", "mean_score", "s1", "s2", "s3", "clears", sep="\t")
    for negative_band, *values in sorted(panel):
        print(f"Q{-negative_band}", *values, sep="\t")


def audit(rows, bands=False):
    groups = defaultdict(list)
    exact = 0
    seen = set()
    for row in rows:
        key = tuple(row[k] for k in ("tier", "model", "phase", "learning_rounds", "world", "seed"))
        if key in seen:
            raise ValueError(f"Duplicate run: {key}")
        seen.add(key)
        score = Decimal(row["score"])
        possible = possible_scores(row)
        if score not in possible:
            raise ValueError(f"{key}: recorded {score}, expected one of {sorted(possible)}")
        exact += len(possible) == 1
        if row["phase"] != "training":
            expected_warmup = EVAL_WARMUPS[row["world"]].get(row["seed"])
            actual_warmup = row.get("warmup_frames")
            if expected_warmup is not None and actual_warmup != expected_warmup:
                raise ValueError(f"{key}: Unexpected warm-up: {actual_warmup!r}; expected {expected_warmup} frames")
            groups[key[:-1]].append((row["seed"], score, row["cleared"] == "true", int(row["furthest_x"])))
    if not seen:
        raise ValueError("Empty run index")
    for group, runs in groups.items():
        seeds = sorted(EVAL_WARMUPS[group[4]])
        if sorted(r[0] for r in runs) != seeds:
            raise ValueError(f"Unexpected seed coverage: {group}")
    print(f"{len(seen)} scores checked: {exact} reconstructed from position, "
          f"{len(seen) - exact} clear scores consistent with finish tick and allowed status bonuses.")
    if bands:
        print_progress_bands(groups)
        return
    for group, runs in sorted(groups.items(), key=lambda item: (
            item[0][0], item[0][4], -mean(r[1] for r in item[1]), item[0][1])):
        print(*group, rounded(mean(r[1] for r in runs)), f"{sum(r[2] for r in runs)}/{len(runs)}",
              sep="\t")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", nargs="?", type=Path, default=Path(__file__).with_name("runs.csv"))
    parser.add_argument("--bands", action="store_true", help="report the World 1-1 basic panel by progress band")
    args = parser.parse_args()
    with args.csv.open(encoding="utf-8", newline="") as source:
        audit(csv.DictReader(source), bands=args.bands)
