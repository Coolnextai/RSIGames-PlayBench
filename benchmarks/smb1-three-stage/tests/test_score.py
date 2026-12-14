import csv
import sys
import tempfile
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

BENCHMARK = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(BENCHMARK))
import charts
import score


def read_csv(name):
    with (BENCHMARK / name).open(newline="", encoding="utf-8") as stream:
        return list(csv.DictReader(stream))


class ReleaseTests(unittest.TestCase):
    def test_legacy_csv_matches_release(self):
        legacy = BENCHMARK.parent / "smb1-v3" / "runs.csv"
        self.assertEqual(legacy.read_bytes(), score.CSV_PATH.read_bytes())

    def test_published_scores(self):
        groups = score.load_scores(score.CSV_PATH)
        baseline, _ = score.aggregate(groups["gpt-6.3-astra"]["evaluation"])
        frozen, _ = score.aggregate(groups["gpt-6.3-astra"]["blind"])
        self.assertEqual(round(frozen - baseline, 2), 18.89)
        display, model, *means = score.leaderboard(score.CSV_PATH)[0]
        self.assertEqual((model, round(display, 2)), ("gpt-6.3-astra", 41.88))
        self.assertEqual([round(value, 2) for value in means], [14.93, 14.38, 33.52])

    def test_ranking_charts_match_release_data(self):
        data = charts.rows()
        for lang in ("zh", "en"):
            svg = (BENCHMARK / f"ranking-{lang}.svg").read_text(encoding="utf-8")
            self.assertEqual(svg, charts.draw(lang, data))

    def test_chart_ties_use_competition_rank(self):
        data = [(22, 22, "minimax-m4"), (22, 10, "step-5"), (20, 18, "glm-5.4")]
        root = ET.fromstring(charts.draw("en", data))
        entries = root.findall("{*}g/{*}title")
        self.assertEqual([item.text.split()[0] for item in entries], ["#1", "#1", "#3"])
        self.assertEqual([item.text.split()[-1] for item in entries], ["#3", "#1", "#2"])
        self.assertEqual("".join(root.itertext()).count("First in score and gain"), 1)

    def test_missing_baseline_timing_is_rejected(self):
        rows = read_csv("runs.csv")
        first = rows[0]
        first["warmup_ticks"] = "47"
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "runs.csv"
            with path.open("w", newline="") as stream:
                writer = csv.DictWriter(stream, fieldnames=first)
                writer.writeheader()
                writer.writerows(rows)
            with self.assertRaises(ValueError):
                score.load_scores(path)

    def test_invalid_clear_flags_are_rejected(self):
        for cleared in ("", "unknown", " 1 ", None):
            with self.subTest(cleared=cleared), tempfile.TemporaryDirectory() as directory:
                rows = read_csv("runs.csv")
                target = next(row for row in rows if (
                    row["model"], row["stage"], row["phase"], row["episode"]
                ) == ("claude-opus-5-5", "1-1", "blind", "eval_1-1_s1"))
                self.assertEqual(target["cleared"], "0")
                target["score"] = "98.5"
                if cleared is None:
                    for row in rows:
                        row.pop("cleared")
                else:
                    target["cleared"] = cleared
                path = Path(directory) / "runs.csv"
                with path.open("w", newline="", encoding="utf-8") as stream:
                    writer = csv.DictWriter(stream, fieldnames=rows[0])
                    writer.writeheader()
                    writer.writerows(rows)
                with self.assertRaisesRegex(ValueError, "Invalid cleared flag"):
                    score.load_scores(path)

    def test_replay_ledger_matches_included_runs(self):
        def key(row):
            return tuple(row[k] for k in ("model", "stage", "phase", "episode"))

        flagged = {key(r): r for r in read_csv("runs.csv") if r["supplemental_replay"] == "1"}
        ledger = read_csv("replays.csv")
        self.assertCountEqual(map(key, ledger), flagged.keys())
        for entry in ledger:
            included = flagged[key(entry)]
            self.assertEqual(float(entry["replacement_score"]), float(included["score"]))
            self.assertEqual(entry["warmup_ticks"], included["warmup_ticks"])
            self.assertTrue(entry["reason"] and entry["replay_evidence"])

    def test_display_scale_and_zero_stage(self):
        stages = {s: [12, 12, 12] for s in score.STAGES}
        stages["2-1"] = [0, 0, 0]
        self.assertEqual(score.aggregate(stages)[0], 16)
        self.assertEqual([score.display_score(m) for m in (0, 20, 50)], [0, 40, 100])

    def test_equal_frozen_scores_share_rank(self):
        fixed = {s: [10, 10, 10] for s in score.STAGES}
        groups = {m: {"blind": fixed} for m in ("a", "b")}
        self.assertEqual(score.rank_intervals(groups, repetitions=5), {"a": (1, 1), "b": (1, 1)})
