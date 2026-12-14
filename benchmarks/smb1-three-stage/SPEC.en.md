# Super Mario Bros. · Three-stage frozen retest protocol

[简体中文](SPEC.md) · [Results and replay ledger](README.en.md) · [Field dictionary](FIELDS.md)

This document describes the batch released on 2026-12-05 (UTC). The release tag and ZIP retain the collection identifier `mario-v3-2026-12-05`. Archive paths are relative to the extracted ZIP. [Release](https://github.com/Coolnextai/RSIGames-PlayBench/releases/tag/mario-v3-2026-12-05)

## Tasks, roles and budgets

| Stage | Start x | Goal x | Configured tick_limit | Clear speed reference ticks |
| --- | ---: | ---: | ---: | ---: |
| 1-1 | 40 | 3161 | 3600 | 1600 |
| 2-1 | 40 | 3193 | 3800 | 1800 |
| 1-4 | 40 | 2244 | 3600 | 1500 |

| Phase | Runs per learner and stage | Warm-up frames in order | Player and rules |
| --- | ---: | --- | --- |
| Baseline (evaluation) | 3 | 11, 29, 47 | The named model plays with the basic Harness and an empty skill pack |
| Training (training) | 6 | 0, 8, 16, 24, 32, 40 | The learner writes and revises stage-specific rules. Gemini 4 Hydrogen plays |
| Frozen retest (blind) | 3 | 11, 29, 47 | Hydrogen executes the selected frozen checkpoint on the training stage |

Baseline and retest share start positions, timings and stage tick limits. Both the decision model and rules change. Baseline sample_ticks is 30. Among frozen retests, 78 used 25 and three used 20. Among training episodes, 160 used 25 and two used 20. Each episode.json records the policy. The tick limit controls a different budget from request counts and wall time. Each learner trained once per stage, with reviews and trials recorded in addition to the six training episodes. The phase difference cannot isolate the effect of learning, and the batch contains no held-out stages.

## Execution and freeze evidence

Archive file code/SNAPSHOT.txt identifies base commit 999971c5ad7e2710e71bd24697a8094094015199 plus local changes for this benchmark. Use the release snapshot and freeze hashes to identify this code.

The training and retest executor ID is `gemini-4-hydrogen`. Inspect result.json for executor_model, host_variant and the input digest. Inspect episode.json for policy, skill pack, version and warm-up. The release stores campaign-state.json, freeze.json, freeze.sha256 and evaluation_summary.json under checkpoints/MODEL/STAGE/. The freeze records the selected version, rules, rationale, time and code hashes. Selection may recover an earlier checkpoint. Retest uses the selected version. Kimi used v0 on 2-1 and 1-4 after some training reviews exhausted retries. The episode CSV does not identify immutable provider snapshots.

## Episode scores and aggregation

- For an unfinished run, clamp (max_x − 40) / (goal x − 40) to [0, 1], multiply by 70, round to two decimals and cap at 69.9.
- A clear earns 80 plus survival and speed bonuses, capped at 100. Damage yields 1.5 survival points. With no damage, final power ≥1 earns 5, otherwise 3.5. Speed earns 15 × min(1, reference ticks / max(1, active_play_ticks)), rounded to two decimals.
- Calculate each phase separately. Average the three episode scores per stage, then take the arithmetic mean of the three unrounded stage means multiplied by 2 as the overall score. Sort by frozen score. Phase difference Δ = frozen score − baseline score. Training scores describe the training sessions.
- The release display scale was chosen after collection. D = 60H/19 for H ≤ 19 and D = 60 + 40(H−19)/81 otherwise. It preserves rank order and has different slopes in the two ranges. The display-score difference is D(frozen H) − D(baseline H). Round aggregates to two decimals only for presentation. [Reference implementation](score.py)

## Replays and verification

The [results](README.en.md#replays) and [CSV ledger](replays.csv) identify every flagged run. Retain originals for audit and count each included replacement once. Training replay scores can be compared to the original receipts used during learning. The evidence does not establish that learning was repeated after every replay.

For future collection, register infrastructure fault criteria, log thresholds and a replay cap before running, for example host boot fallback or consecutive executor request failures. Retain low scores, normal deaths and ordinary budget exhaustion. Preserve original receipts and logs for faults, repeat with the same executor, rules, budget and warm-up, and link both attempts with the reason and evidence. For this batch, the ledger describes the evidence actually available.

Run `make verify` from the repository root to check scores and ranks. Use `python3 benchmarks/smb1-three-stage/score.py --ci` for conditional rank intervals. Live reproduction also requires the game environment, model access and matching runtime configuration. [Submission manifest](submission-template.json)
