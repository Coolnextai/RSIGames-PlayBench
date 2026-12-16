# 术语与版本 · Terms and versions

| 术语 / Term | 在本项目中的含义 / Meaning |
| --- | --- |
| 裸跑 / bare | 模型直接根据当前观测选动作。The model acts from its current observation without Harness assistance. |
| 独立重试 / independent retries (best-of-3) | 短任务复用裸跑首试，失败后独立重来，最多三次。The first bare attempt counts toward the same three-attempt budget. |
| 短任务 Harness / short-task Harness | 视觉子目标、卡顿自检与失败反思。A visual control loop with subgoals, stall checks and reflection after failure. |
| 基础 Harness / basic Harness | 整关单局控制层，遇险交权、待机原地防守，跨局清空。Single-episode control with hazard handoff and stationary defense. |
| 冻结规则 / frozen rules | 跨局训练后锁为只读的控制规则。Rules held fixed during evaluation. |
| 起跑种子 / starting seed | 整关实验中用预热帧改变起跑时机。A warm-up offset that changes the starting timing. |

| 标识 / Version | 内容与状态 / Scope and status |
| --- | --- |
| [smb1-v1](../archive/smb1-v1/README.md) | 历史 24 题提案，标准集与留出集，每题五局，无正式榜单。Archived proposal with an event scorer and no official results. |
| [适配器 / adapter v0.2](../archive/smb1-v1/replay-protocol.md) | v1 的回放与标定协议草案。Archived design for converting controller input to frame events. |
| [短任务 / short tasks (smb1-v2)](../archive/smb1-v2/README.en.md) | 已归档，2026-12-02 实测的 20 道公开题。Archived results on 20 public tasks. Jump success requires four consecutive grounded frames in the target area (eight in v1). |
| [World 1-1 v1.0.1](../benchmarks/world-1-1/SPEC.md) | 历史单关规范，固定结构化观测、10 秒时限与推进分档。Historical single-stage execution profile. [v1.0 与历史实验 / Historical conformance](../benchmarks/world-1-1/conformance-2026-12-03.md) |
| [马力欧三关 / Three-stage Mario](../benchmarks/smb1-three-stage/SPEC.md) | 每模型每关基础 3 局、训练 6 局、Hydrogen 同关冻结复测 3 局。Three stages, ten learners, one training campaign per learner and stage. |
| [实时整局评测标准 / real-time protocol v2.0](realtime-protocol-v2.md) | 跨游戏三档评测规约，适用于整局实时任务。Three-tier protocol for full real-time episodes. |
| [learning-layer-v2](../benchmarks/world-1-1/README.en.md) | 1-1 整关实验的外部学习框架。The experimental learning framework used for World 1-1. Its original runner and rule-revision code await publication. |
| `ckpt-r5` / `ckpt-r10` | 连同规则作者标识冻结轮次。Astra 与 Neon 各自的五轮截点在原索引都叫 v4，Astra 十轮截点为 v5。The aliases name model-specific freeze rounds. Training logs retain their original evolving rule labels. |
| [media-v2](https://github.com/Coolnextai/RSIGames-Play/releases/tag/media-v2) | 上游代表录像的发布标签。Release tag for selected MP4s. |

## 马力欧三关评测模型标识 / Model IDs

本批采用发布包中的标识。以下日期为 27 个 freeze.json 记录的冻结日期（UTC 2026-12-04）。历史 1-1 榜采集于 2026-12-03。相近名称仅用于跨表查找，服务商快照和每次请求的 UTC 时间未在 CSV 中披露。

| 展示名 / Display | 三关评测 CSV ID | 历史 1-1 ID |
| --- | ---: | ---: |
| MiniMax M4 | minimax-m4 | — |
| Qwen4 Max | qwen4-max | qwen4-max |
| Gemini 4 Carbon | gemini-4-carbon | gemini-4-carbon |
| Step 5 | step-5 | step-5 |
| GLM 5.4 | glm-5.4 | glm-5.4-or |
| DeepSeek Flash | deepseek-flash | deepseek-v4.1-flash-1017 |
| Kimi K3.1 Pro | kimi-k3.1-pro | kimi-k3.1-pro |
| GPT-6.2 Astra | gpt-6.2-astra | gpt-6.2-astra |
| Claude Opus 5.5 | claude-opus-5-5 | claude-opus-5-5 |

[中文首页](../README.md) · [English overview](../README.en.md)
