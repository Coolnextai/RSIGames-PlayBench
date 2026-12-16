# Super Mario Bros. · CSV 字段 / Field dictionary

[runs.csv](runs.csv) 收录 360 局，每个键只保留最后纳入本批的记录。The unique key is **(model, stage, phase, episode)**. Baseline and frozen retests reuse the same episode labels. Include the phase in joins and filenames. To compare a matched start across phases, select evaluation and blind separately and pair the rows by model, stage, episode and warmup_ticks.

| Column | Meaning |
| --- | --- |
| model | 本批模型标识。Learner ID in tier 2, player ID in tier 1. See [version glossary](../../docs/glossary.md). |
| stage | SMB1 level, one of 1-1, 2-1, 1-4. |
| phase | evaluation = 基础评测 (tier 1), training = 训练 (tier 2), blind = 同关冻结复测 (tier 2). The last value is the original on-disk identifier. |
| episode | eval_STAGE_s1/s2/s3 for baseline and frozen retests, r01-STAGE through r06-STAGE for training. |
| warmup_ticks | 起跑预热帧数。Frames advanced before the run starts. |
| score | 纳入统计的单局分 (0–100). Per-episode points before any cross-stage aggregation. |
| cleared | 1 = stage cleared, 0 = unfinished. All 90 frozen rows have 0. |
| max_x | 本局达到的最远横坐标。Maximum horizontal position in game coordinates. |
| active_play_ticks | 活跃游玩帧数。Active play ticks used for the clear speed bonus. |
| hurt_count | 本局受伤次数。Damage events during the run. |
| final_power_level | 终局形态。Final power level, with 0 for small Mario and ≥1 for a powered-up form. |
| result | Observed terminal labels: mario_died (死亡), stalled_limit (停滞上限), stopped (运行停止). A terminal label alone does not identify an infrastructure fault. |
| supplemental_replay | 1 = this included episode came from a supplemental run, 0 = unflagged. Join to [replays.csv](replays.csv) on the full key. |
| video | MP4 path relative to the extracted [release ZIP](https://github.com/Coolnextai/RSIGames-PlayBench/releases/tag/mario-v3-2026-12-14). The same directory holds episode.json and result.json. |

## 补跑索引 / Replay ledger

[replays.csv](replays.csv) has one row per flagged run. The first four columns are the join key. original_score and original_result come from original_evidence (path inside the ZIP). replacement_score, warmup_ticks and rule_version describe the included attempt. reason names the published replay category, as evidenced by replay_evidence. The ledger is an audit trail and contributes no additional episodes to scoring.
