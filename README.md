<div align="center">

# RSIGames-PlayBench：AI 能不能自己把游戏越玩越好？

大模型逐局总结操作规则。PlayBench 比较模型亲自操作和统一执行器按这些规则操作时的得分。

[![Models: 10](https://img.shields.io/badge/Models-10-38678a)](benchmarks/smb1-three-stage/README.md) [![Improved: 8/10](https://img.shields.io/badge/Improved-8%2F10-1a15af)](benchmarks/smb1-three-stage/README.md) [![Code: Apache-2.0](https://img.shields.io/badge/Code-Apache--2.0-38678a)](LICENSE) [![Docs and data: CC BY 4.0](https://img.shields.io/badge/Docs_%26_data-CC_BY_4.0-776b55)](LICENSES/CC-BY-4.0.txt)

[English](README.en.md) · **简体中文**

</div>

## 马力欧三关 · 自学习前后对比

**10 个模型中有 8 个在自学习后的冻结复测中得分更高。** 平均综合得分从 22.19 升至 32.17，约提高 45%。在 90 组同关卡、同起跑时机的配对中，71 组复测得分高于基础评测。

**GPT-6.3 Astra 以 41.88 分位列复测第一**，其次是 Qwen4 Max（38.70）和 MiniMax M4（37.75）。**MiniMax M4 的综合得分增幅最大（+21.10 分，+127%）**，GPT-6.3 Astra 排名第二（+18.89 分，较基础得分提高 82%）。

基础评测由模型自己操作。进入自学习阶段后，模型观察每局结果、编写和修订控制规则，由 Gemini 4 Hydrogen 操作。每关练习六局后冻结规则，在同样的三个起跑时机复测。因此，前后分差同时包含规则和执行器变化的影响。

![十个模型的基础得分、自学习后得分、分差和增幅名次](benchmarks/smb1-three-stage/ranking-zh.svg)

图中综合得分是三关均分的算术平均乘以 2。按自学习后得分排主榜，右侧按 Δ（冻结得分 − 基础得分）标出增幅名次。

| 单局分（每阶段 90 局） | 基础评测 | 自学习后 |
| --- | ---: | ---: |
| 1-1 平均 | 11.87 | 18.29 |
| 2-1 平均 | 10.22 | 11.59 |
| 1-4 平均 | 11.19 | 18.38 |
| 最高单局分 | 41.61 | 54.41 |

[如何读懂成绩](benchmarks/smb1-three-stage/READING.md) · [逐关成绩与补跑记录](benchmarks/smb1-three-stage/README.md) · [评测规范](benchmarks/smb1-three-stage/SPEC.md) · [逐局数据](benchmarks/smb1-three-stage/runs.csv)

### 同一起点 · 自学习前后对比

每一行的两局都来自同一关卡、同一开局时机（括号内为预热帧数）。左边是模型自己操作，右边是自学习后由 Hydrogen 执行它写下的规则。动图从开局到录像末帧等距抽取 32 帧，方便比较路线。图下列出终局回执的评测分、最远横坐标和推进比例。

| 案例 | 基础评测 · 模型自己操作 | 自学习后 · Hydrogen 按规则操作 |
| --- | --- | --- |
| **分数上升 · MiniMax M4**（本批 Δ 最大）<br>2-1 · s1（11 帧）<br>Δ +26.40 | ![MiniMax M4 2-1 s1 基础](benchmarks/smb1-three-stage/media/minimax-2-1-s1-baseline.gif)<br>**6.64** · x=339 (9.5%) | ![MiniMax M4 2-1 s1 冻结](benchmarks/smb1-three-stage/media/minimax-2-1-s1-frozen.gif)<br>**33.04** · x=1528 (47.2%) |
| **分数接近 · DeepSeek Flash**<br>1-4 · s3（47 帧）<br>Δ +0.57 | ![DeepSeek Flash 1-4 s3 基础](benchmarks/smb1-three-stage/media/deepseek-flash-1-4-s3-baseline.gif)<br>**13.09** · x=452 (18.7%) | ![DeepSeek Flash 1-4 s3 冻结](benchmarks/smb1-three-stage/media/deepseek-flash-1-4-s3-frozen.gif)<br>**13.66** · x=470 (19.5%) |
| **分数下降 · GPT-6.2 Astra**<br>1-1 · s1（11 帧）<br>Δ -22.93 | ![GPT-6.2 Astra 1-1 s1 基础](benchmarks/smb1-three-stage/media/gpt-6.2-astra-1-1-s1-baseline.gif)<br>**41.61** · x=1895 (59.4%) | ![GPT-6.2 Astra 1-1 s1 冻结](benchmarks/smb1-three-stage/media/gpt-6.2-astra-1-1-s1-frozen.gif)<br>**18.68** · x=873 (26.7%) |

这三组按单局分差选例。MiniMax 的 +26.40 是它九组配对中的最大增幅，中位数为 +9.08。DeepSeek 此例接近持平，Astra 此例下降。 [查看十个模型各自的中位配对](benchmarks/smb1-three-stage/README.md#gallery)

<a id="verify"></a>

### 离线复核

~~~sh
make verify
make charts
python3 benchmarks/smb1-three-stage/score.py --ci
~~~

在仓库根目录运行，只需 Python 3 标准库和 make。 [360 局录像与源码](https://github.com/Coolnextai/RSIGames-PlayBench/releases/tag/mario-v3-2026-12-14) · [历史 World 1-1](benchmarks/world-1-1/README.md) · [更早的评测](archive/README.md)

自有代码采用 Apache-2.0，原创文档与数据采用 CC BY 4.0。游戏画面权利归原权利人。仓库不分发 ROM。 [许可与署名](LICENSE) · [上游框架](https://github.com/Coolnextai/RSIGames-Play) · [后续计划](ROADMAP.md)
