<div align="center">

# RSIGames-PlayBench — Can AI get better at playing games on its own?

Models write rules from each game. PlayBench compares their scores with those of a shared executor following their rules.

[![Models: 10](https://img.shields.io/badge/Models-10-38678a)](benchmarks/smb1-three-stage/README.en.md) [![Improved: 8/10](https://img.shields.io/badge/Improved-8%2F10-1a15af)](benchmarks/smb1-three-stage/README.en.md) [![Code: Apache-2.0](https://img.shields.io/badge/Code-Apache--2.0-38678a)](LICENSE) [![Docs and data: CC BY 4.0](https://img.shields.io/badge/Docs_%26_data-CC_BY_4.0-776b55)](LICENSES/CC-BY-4.0.txt)

**English** · [简体中文](README.md)

</div>

## Super Mario Bros. · Before and after self-learning

**Eight of ten models scored higher in the frozen retest after self-learning.** Mean score rose from 22.19 to 32.17, about 45%. The retest scored higher in 71 of 90 pairs matched by stage and starting time.

**GPT-6.3 Astra led the retest with 41.88 points**, followed by Qwen4 Max (38.70) and MiniMax M4 (37.75). **MiniMax M4 posted the largest absolute gain (+21.10 points, +127%)**, with GPT-6.3 Astra second (+18.89 points, +82% over baseline).

Each model first plays the three stages itself. During self-learning, it reviews each episode and revises control rules while Gemini 4 Hydrogen plays. After six practice episodes per stage, Hydrogen retests the frozen rules at the same three start timings. The score change includes the effects of switching both the rules and the player.

![Baseline score, post-learning score, gain and gain rank for ten models](benchmarks/smb1-three-stage/ranking-en.svg)

Each model’s score is twice the arithmetic mean of its three stage means. The chart is ordered by post-learning score. The right column ranks gains by Δ (frozen score minus baseline score).

| Episode scores (90 per phase) | Baseline | After self-learning |
| --- | ---: | ---: |
| 1-1 mean | 11.87 | 18.29 |
| 2-1 mean | 10.22 | 11.59 |
| 1-4 mean | 11.19 | 18.38 |
| Best single episode | 41.61 | 54.41 |

[How to read the results](benchmarks/smb1-three-stage/READING.en.md) · [Stage scores and replay ledger](benchmarks/smb1-three-stage/README.en.md) · [Protocol](benchmarks/smb1-three-stage/SPEC.en.md) · [Episode data](benchmarks/smb1-three-stage/runs.csv)

### Before and after self-learning from matched starts

Each pair shares a stage and start timing (warm-up frames in parentheses). The learner plays on the left and Hydrogen follows its rules after self-learning on the right. Each preview samples 32 evenly spaced frames from the first to the last recorded frame so you can compare routes. Captions give the recorded episode score, furthest x and percentage of the stage traversed.

| Case | Baseline · learner plays | After self-learning · Hydrogen follows the rules |
| --- | --- | --- |
| **Increase · MiniMax M4** (largest Δ)<br>2-1 · s1 (11 frames)<br>Δ +26.40 | ![MiniMax M4 2-1 s1 baseline](benchmarks/smb1-three-stage/media/minimax-2-1-s1-baseline.gif)<br>**6.64** · x=339 (9.5%) | ![MiniMax M4 2-1 s1 frozen](benchmarks/smb1-three-stage/media/minimax-2-1-s1-frozen.gif)<br>**33.04** · x=1528 (47.2%) |
| **Near match · DeepSeek Flash**<br>1-4 · s3 (47 frames)<br>Δ +0.57 | ![DeepSeek Flash 1-4 s3 baseline](benchmarks/smb1-three-stage/media/deepseek-flash-1-4-s3-baseline.gif)<br>**13.09** · x=452 (18.7%) | ![DeepSeek Flash 1-4 s3 frozen](benchmarks/smb1-three-stage/media/deepseek-flash-1-4-s3-frozen.gif)<br>**13.66** · x=470 (19.5%) |
| **Decrease · GPT-6.2 Astra**<br>1-1 · s1 (11 frames)<br>Δ -22.93 | ![GPT-6.2 Astra 1-1 s1 baseline](benchmarks/smb1-three-stage/media/gpt-6.2-astra-1-1-s1-baseline.gif)<br>**41.61** · x=1895 (59.4%) | ![GPT-6.2 Astra 1-1 s1 frozen](benchmarks/smb1-three-stage/media/gpt-6.2-astra-1-1-s1-frozen.gif)<br>**18.68** · x=873 (26.7%) |

These examples illustrate different episode-score changes. MiniMax’s +26.40 is its largest gain across nine pairs, with a median of +9.08. The DeepSeek pair changes little and the Astra pair declines. [See the median pair for each of the ten learners](benchmarks/smb1-three-stage/README.en.md#gallery)

<a id="verify"></a>

### Offline verification

~~~sh
make verify
make charts
python3 benchmarks/smb1-three-stage/score.py --ci
~~~

Run from the repository root with make and the Python 3 standard library. [324 recordings and source](https://github.com/Coolnextai/RSIGames-PlayBench/releases/tag/mario-v3-2026-12-05) · [Historical World 1-1](benchmarks/world-1-1/README.en.md) · [Earlier benchmarks](archive/README.md)

Project code uses Apache-2.0 and original documents and data use CC BY 4.0. Game footage belongs to its rights holders. No ROM is distributed. [Attribution](LICENSE) · [Upstream framework](https://github.com/Coolnextai/RSIGames-Play) · [Roadmap](ROADMAP.md)
