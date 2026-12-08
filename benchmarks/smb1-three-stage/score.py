"""Recompute the three-stage Mario phase scores and conditional frozen-retest rank intervals."""
import argparse
import csv
import math
import random
import statistics
from collections import defaultdict
from pathlib import Path

STAGES = ("1-1", "2-1", "1-4")
GOAL = dict(zip(STAGES, (3161, 3193, 2244)))
REFERENCE = dict(zip(STAGES, (1600, 1800, 1500)))


def episode_score(row):
    stage = row["stage"]
    if row["cleared"] == "0":
        progress = (int(row["max_x"]) - 40) / (GOAL[stage] - 40)
        return min(69.9, round(70 * max(0, min(1, progress)), 2))
    survival = 1.5 if int(row["hurt_count"]) else (5 if int(row["final_power_level"]) >= 1 else 3.5)
    speed = round(15 * min(1, REFERENCE[stage] / max(1, int(row["active_play_ticks"]))), 2)
    return round(min(100, 80 + survival + speed), 2)


WARMUPS = {"evaluation": (11, 29, 47), "training": (0, 8, 16, 24, 32, 40),
           "blind": (11, 29, 47)}
CSV_PATH = Path(__file__).with_name("runs.csv")


def load_scores(path):
    groups = defaultdict(lambda: defaultdict(lambda: defaultdict(list)))
    seen = set()
    with Path(path).open(encoding="utf-8", newline="") as stream:
        for row in csv.DictReader(stream):
            model, stage, phase, episode = (row[k] for k in ("model", "stage", "phase", "episode"))
            key = model, stage, phase, episode
            if stage not in STAGES or phase not in WARMUPS:
                raise ValueError(f"Unknown stage or phase: {key}")
            warmup = int(row["warmup_ticks"])
            if warmup not in WARMUPS[phase]:
                raise ValueError(f"Unexpected warm-up: {key}")
            index = WARMUPS[phase].index(warmup) + 1
            expected = f"r{index:02}-{stage}" if phase == "training" else f"eval_{stage}_s{index}"
            score = float(row["score"])
            if episode != expected or key in seen or episode_score(row) != score:
                raise ValueError(f"Invalid episode ID, duplicate or score mismatch: {key}")
            seen.add(key)
            groups[model][phase][stage].append((index, score))
    if len(groups) != 9:
        raise ValueError("Expected nine learners")
    for model, phases in groups.items():
        for phase, warmups in WARMUPS.items():
            for stage in STAGES:
                if len(phases[phase][stage]) != len(warmups):
                    raise ValueError(f"Incomplete episode set: {model} {phase} {stage}")
                # Keep seeded resampling independent of CSV row order.
                phases[phase][stage] = [score for _, score in sorted(phases[phase][stage])]
    return groups


def display_score(h):
    return 60 * h / 19 if h <= 19 else 60 + 40 * (h - 19) / 81


def aggregate(stages):
    means = [statistics.mean(stages[s]) for s in STAGES]
    return statistics.harmonic_mean(means), means


def leaderboard(path):
    """Return the original display-score tuple format for existing callers."""
    results = []
    for model, phases in load_scores(path).items():
        h, means = aggregate(phases["blind"])
        results.append((display_score(h), model, *means))
    return sorted(results, reverse=True)


def rank_intervals(groups, repetitions=5000, seed=42):
    """Resample three runs per learner and stage, conditional on this training run."""
    rng = random.Random(seed)
    ranks = defaultdict(list)
    for _ in range(repetitions):
        draw = {}
        for model in sorted(groups):
            stages = groups[model]["blind"]
            means = [sum(rng.choices(stages[s], k=3)) / 3 for s in STAGES]
            draw[model] = statistics.harmonic_mean(means)
        for model, value in draw.items():
            ranks[model].append(1 + sum(other > value for other in draw.values()))
    result = {}
    for model, samples in ranks.items():
        samples.sort()
        result[model] = tuple(samples[math.ceil(p * repetitions) - 1] for p in (0.05, 0.95))
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ci", action="store_true", help="include 90% conditional rank intervals")
    args = parser.parse_args()
    groups = load_scores(CSV_PATH)
    intervals = rank_intervals(groups) if args.ci else {}
    print("Model                  Base H  Frozen H   Delta H  Display     1-1     2-1     1-4"
          + ("  Rank 90%" if args.ci else ""))
    for model in sorted(groups, key=lambda m: aggregate(groups[m]["blind"])[0], reverse=True):
        base, _ = aggregate(groups[model]["evaluation"])
        frozen, means = aggregate(groups[model]["blind"])
        line = f"{model:20} {base:8.2f} {frozen:9.2f} {frozen-base:+9.2f} {display_score(frozen):8.2f}"
        line += "".join(f" {v:7.2f}" for v in means)
        if args.ci:
            lo, hi = intervals[model]
            line += f"  {lo}-{hi}"
        print(line)


if __name__ == "__main__":
    main()
