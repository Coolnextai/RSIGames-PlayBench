# Super Mario Bros. · Before and after self-learning

[简体中文](README.md) · [How to read the results](READING.en.md) · [PlayBench](../../README.en.md)

**Eight of ten models scored higher after self-learning.** Mean score across the ten models rose from 22.19 to 32.17, about 45%. The retest scored higher in 71 of 90 pairs matched by stage and starting time.

Each model first plays the three stages itself. During self-learning, it reviews each episode and revises control rules while Gemini 4 Hydrogen plays. After six practice episodes per stage, Hydrogen retests the frozen rules at the same three start timings. The score change includes the effects of switching both the rules and the player. This batch includes 90 baseline episodes, 180 training episodes and 90 frozen retests. No retest cleared a stage.

<a id="results"></a>

## Scores and gains after self-learning

![Baseline score, post-learning score, gain and gain rank for ten models](ranking-en.svg)

| Learner | Rank after learning | Baseline score | Score after learning | Δ | Gain rank | Relative change | Pairs up |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| GPT-6.3 Astra | 1 | 22.99 | 41.88 | +18.89 | 2 | +82% | 8/9 |
| Qwen4 Max | 2 | 25.51 | 38.70 | +13.19 | 5 | +52% | 9/9 |
| MiniMax M4 | 3 | 16.65 | 37.75 | +21.10 | 1 | +127% | 9/9 |
| GLM 5.4 | 4 | 18.72 | 36.68 | +17.96 | 3 | +96% | 5/9 |
| Step 5 | 5 | 21.08 | 33.24 | +12.16 | 6 | +58% | 9/9 |
| Gemini 4 Carbon | 6 | 16.14 | 32.56 | +16.42 | 4 | +102% | 8/9 |
| DeepSeek Flash | 7 | 24.27 | 27.88 | +3.61 | 8 | +15% | 7/9 |
| Kimi K3.1 Pro | 8 | 19.16 | 27.44 | +8.28 | 7 | +43% | 8/9 |
| GPT-6.2 Astra | 9 | 33.63 | 27.39 | -6.24 | 10 | -19% | 3/9 |
| Claude Opus 5.5 | 10 | 23.77 | 18.16 | -5.62 | 9 | -24% | 5/9 |

“After learning” refers to the frozen retest in the protocol (`phase = blind` in the per-run CSV). The overall score is twice the arithmetic mean of the three stage means.

Δ uses unrounded scores. Relative change is Δ divided by baseline score. Each learner has nine stage-and-start pairs. A pair counts as up only when its retest episode score is strictly higher.

**GPT-6.3 Astra led in final score (41.88), while MiniMax M4 led in gain (+21.10).** GPT-6.3 Astra reached 33.52 on stage 1-4 and rose from 22.99 to 41.88 (+82%). MiniMax, Qwen and Step improved on all nine matched starts. GLM 5.4 recorded the third-largest gain (+17.96). GPT-6.2 Astra had the highest baseline (33.63) and fell by 6.24. Claude fell by 5.62 despite scoring higher in five pairs.

Across learners, mean Δ was +9.98 and median Δ was +12.68. Baseline score and Δ had a Pearson correlation of about −0.72. Baseline score is itself subtracted when computing Δ, which limits what this association can tell us about learning ability.

| Learner | 1-1 mean | 2-1 mean | 1-4 mean | Baseline score | Δ | Frozen score | Frozen rank interval¹ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| GPT-6.3 Astra | 14.93 | 14.38 | 33.52 | 22.99 | +18.89 | 41.88 | 1–3 |
| Qwen4 Max | 30.32 | 11.66 | 16.07 | 25.51 | +13.19 | 38.70 | 1–6 |
| MiniMax M4 | 18.74 | 21.63 | 16.26 | 16.65 | +21.10 | 37.75 | 1–5 |
| GLM 5.4 | 12.89 | 10.88 | 31.24 | 18.72 | +17.96 | 36.68 | 2–5 |
| Step 5 | 23.31 | 10.45 | 16.10 | 21.08 | +12.16 | 33.24 | 3–7 |
| Gemini 4 Carbon | 21.66 | 10.80 | 16.39 | 16.14 | +16.42 | 32.56 | 3–7 |
| DeepSeek Flash | 18.57 | 9.79 | 13.46 | 24.27 | +3.61 | 27.88 | 7–9 |
| Kimi K3.1 Pro | 17.64 | 9.75 | 13.78 | 19.16 | +8.28 | 27.44 | 4–9 |
| GPT-6.2 Astra | 21.26 | 9.21 | 10.61 | 33.63 | -6.24 | 27.39 | 7–9 |
| Claude Opus 5.5 | 3.56 | 7.35 | 16.32 | 23.77 | -5.62 | 18.16 | 10–10 |

Stage columns average the frozen episode scores.

<a id="limitations"></a>

### Interpreting rank intervals

¹ The 90% rank intervals reflect variation across starts for fixed rules. Each learner trained once per stage. Within each learner and stage, resample three frozen episodes with replacement. Recompute scores and ranks 5,000 times (seed 42), rank equal scores equally, and report the 5th and 95th percentile ranks. These intervals omit retraining variance. Overlap alone cannot establish equivalence.

<a id="gallery"></a>

## Median pair for each learner

For each learner, pair the three stages and three starting timings to obtain nine pairs. Sort them by frozen minus baseline episode score and select the fifth. Break ties by stage order (1-1, 2-1, 1-4), then by s1, s2, s3. Here Δ is a difference in episode scores. The leaderboard’s Δ uses three-stage overall scores.

Each pair shares a stage and start timing (warm-up frames in parentheses). The learner plays on the left and Hydrogen uses its frozen rules on the right, so the difference includes both changes. Each preview samples 32 evenly spaced frames from the first to the last recorded frame so you can compare routes. Captions give the recorded episode score, furthest x and percentage of the stage traversed.

| Case | Baseline · learner plays | Frozen retest · Hydrogen plays |
| --- | --- | --- |
| **GPT-6.3 Astra**<br>1-1 · s1 (11 frames)<br>Δ +11.37 | ![GPT-6.3 Astra 1-1 s1 baseline](media/gpt-6.3-astra-1-1-s1-baseline.gif)<br>**3.57** · x=199 (5.1%) | ![GPT-6.3 Astra 1-1 s1 frozen](media/gpt-6.3-astra-1-1-s1-frozen.gif)<br>**14.94** · x=706 (21.3%) |
| **MiniMax M4**<br>2-1 · s3 (47 frames)<br>Δ +9.08 | ![MiniMax M4 2-1 s3 baseline](media/minimax-2-1-s3-baseline.gif)<br>**9.86** · x=484 (14.1%) | ![MiniMax M4 2-1 s3 frozen](media/minimax-2-1-s3-frozen.gif)<br>**18.94** · x=893 (27.1%) |
| **Qwen4 Max**<br>1-4 · s1 (11 frames)<br>Δ +2.48 | ![Qwen4 Max 1-4 s1 baseline](media/qwen4-max-1-4-s1-baseline.gif)<br>**13.59** · x=468 (19.4%) | ![Qwen4 Max 1-4 s1 frozen](media/qwen4-max-1-4-s1-frozen.gif)<br>**16.07** · x=546 (23.0%) |
| **Gemini 4 Carbon**<br>1-4 · s2 (29 frames)<br>Δ +4.77 | ![Gemini 4 Carbon 1-4 s2 baseline](media/gemini-4-carbon-1-4-s2-baseline.gif)<br>**11.62** · x=406 (16.6%) | ![Gemini 4 Carbon 1-4 s2 frozen](media/gemini-4-carbon-1-4-s2-frozen.gif)<br>**16.39** · x=556 (23.4%) |
| **Step 5**<br>1-1 · s2 (29 frames)<br>Δ +3.48 | ![Step 5 1-1 s2 baseline](media/step-5-1-1-s2-baseline.gif)<br>**15.61** · x=736 (22.3%) | ![Step 5 1-1 s2 frozen](media/step-5-1-1-s2-frozen.gif)<br>**19.09** · x=891 (27.3%) |
| **GLM 5.4**<br>1-1 · s1 (11 frames)<br>Δ +8.68 | ![GLM 5.4 1-1 s1 baseline](media/glm-5.4-1-1-s1-baseline.gif)<br>**3.77** · x=208 (5.4%) | ![GLM 5.4 1-1 s1 frozen](media/glm-5.4-1-1-s1-frozen.gif)<br>**12.45** · x=595 (17.8%) |
| **DeepSeek Flash**<br>1-4 · s3 (47 frames)<br>Δ +0.57 | ![DeepSeek Flash 1-4 s3 baseline](media/deepseek-flash-1-4-s3-baseline.gif)<br>**13.09** · x=452 (18.7%) | ![DeepSeek Flash 1-4 s3 frozen](media/deepseek-flash-1-4-s3-frozen.gif)<br>**13.66** · x=470 (19.5%) |
| **Kimi K3.1 Pro**<br>2-1 · s1 (11 frames)<br>Δ +4.31 | ![Kimi K3.1 Pro 2-1 s1 baseline](media/kimi-k3.1-pro-2-1-s1-baseline.gif)<br>**5.15** · x=272 (7.4%) | ![Kimi K3.1 Pro 2-1 s1 frozen](media/kimi-k3.1-pro-2-1-s1-frozen.gif)<br>**9.46** · x=466 (13.5%) |
| **GPT-6.2 Astra**<br>2-1 · s3 (47 frames)<br>Δ -2.49 | ![GPT-6.2 Astra 2-1 s3 baseline](media/gpt-6.2-astra-2-1-s3-baseline.gif)<br>**10.88** · x=530 (15.5%) | ![GPT-6.2 Astra 2-1 s3 frozen](media/gpt-6.2-astra-2-1-s3-frozen.gif)<br>**8.39** · x=418 (12.0%) |
| **Claude Opus 5.5**<br>2-1 · s1 (11 frames)<br>Δ +0.71 | ![Claude Opus 5.5 2-1 s1 baseline](media/claude-opus-5-5-2-1-s1-baseline.gif)<br>**6.64** · x=339 (9.5%) | ![Claude Opus 5.5 2-1 s1 frozen](media/claude-opus-5-5-2-1-s1-frozen.gif)<br>**7.35** · x=371 (10.5%) |

To watch the full recordings, extract the release, open index.html and select the learner, stage, start and phase listed above. [Release](https://github.com/Coolnextai/RSIGames-PlayBench/releases/tag/mario-v3-2026-12-05)

<a id="replays"></a>

## Supplemental replay ledger

Of the 18 flagged episodes, 10 were training runs and 8 were frozen retests. The 17 boot-fallback originals scored 0 and never moved beyond x=40. The release replay scripts also check for a boot-fallback marker in the original operations log. The archive retains the original checkpoint summaries and replacement paths, but omits those 17 original operation logs. For Carbon 1-1 s2, six consecutive executor requests failed after a rejected action. Its original log and video are in superseded/carbon-1-1-s2/.

The archive’s scores.json lists each source directory. See code/experiments/smb1_v3_fixcheck/replay_interrupted_episodes.py for the boot-fallback predicate and complete_astra_qwen.py in the same directory for Qwen’s replays.

| Learner | Stage | Phase | Episode | Original | Reason | Pack | Warm-up | Included |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Claude Opus 5.5 | 1-1 | Training | r06-1-1 | 0.00 | Boot fallback | v8 | 40 | 3.43 |
| Claude Opus 5.5 | 1-1 | Frozen | eval_1-1_s1 | 0.00 | Boot fallback | v2 | 11 | 3.36 |
| Claude Opus 5.5 | 1-1 | Frozen | eval_1-1_s2 | 0.00 | Boot fallback | v2 | 29 | 3.97 |
| Claude Opus 5.5 | 1-1 | Frozen | eval_1-1_s3 | 0.00 | Boot fallback | v2 | 47 | 3.36 |
| Claude Opus 5.5 | 2-1 | Training | r02-2-1 | 0.00 | Boot fallback | v1 | 8 | 6.99 |
| Claude Opus 5.5 | 1-4 | Training | r03-1-4 | 0.00 | Boot fallback | v1 | 16 | 16.39 |
| Claude Opus 5.5 | 1-4 | Training | r05-1-4 | 0.00 | Boot fallback | v3 | 32 | 13.21 |
| Gemini 4 Carbon | 1-1 | Frozen | eval_1-1_s2 | 3.59 | Executor errors | v1 | 29 | 32.07 |
| Gemini 4 Carbon | 1-1 | Frozen | eval_1-1_s3 | 0.00 | Boot fallback | v1 | 47 | 15.32 |
| Gemini 4 Carbon | 2-1 | Training | r04-2-1 | 0.00 | Boot fallback | v1 | 24 | 10.88 |
| Gemini 4 Carbon | 2-1 | Training | r05-2-1 | 0.00 | Boot fallback | v1 | 32 | 10.21 |
| Gemini 4 Carbon | 1-4 | Training | r01-1-4 | 0.00 | Boot fallback | v0 | 0 | 12.89 |
| Gemini 4 Carbon | 1-4 | Training | r02-1-4 | 0.00 | Boot fallback | v0 | 8 | 13.53 |
| MiniMax M4 | 1-4 | Training | r04-1-4 | 0.00 | Boot fallback | v2 | 24 | 16.26 |
| MiniMax M4 | 1-4 | Frozen | eval_1-4_s2 | 0.00 | Boot fallback | v4 | 29 | 16.26 |
| Qwen4 Max | 2-1 | Training | r06-2-1 | 0.00 | Boot fallback | v5 | 40 | 8.81 |
| Qwen4 Max | 2-1 | Frozen | eval_2-1_s1 | 0.00 | Boot fallback | v3 | 11 | 10.88 |
| Qwen4 Max | 2-1 | Frozen | eval_2-1_s2 | 0.00 | Boot fallback | v3 | 29 | 11.32 |

Kimi froze v0 on 2-1 and 1-4 after some training reviews exhausted retries. All retests on those stages used v0. No Kimi episode carries a supplemental replay flag.

[Per-run evidence paths](replays.csv) · [Fields and join key](FIELDS.md)

## Offline verification

From the repository root run

~~~sh
make verify
make charts
python3 benchmarks/smb1-three-stage/score.py --ci
~~~

Open index.html in the extracted release to browse the included videos by learner, stage and phase. [Release](https://github.com/Coolnextai/RSIGames-PlayBench/releases/tag/mario-v3-2026-12-05) · [Protocol](SPEC.en.md) · [Per-run CSV](runs.csv)
