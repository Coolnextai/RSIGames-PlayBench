"""Draw the Mario ranking bar charts (zh/en) from runs.csv.

Standard library only. Run from the repository root:

    python3 benchmarks/smb1-three-stage/charts.py
"""
from html import escape
from math import ceil
from pathlib import Path

from score import CSV_PATH, aggregate, load_scores

HERE = Path(__file__).parent

NAMES = {
    "gpt-6.3-astra": "GPT-6.3 Astra",
    "qwen4-max": "Qwen4 Max",
    "minimax-m4": "MiniMax M4",
    "glm-5.4": "GLM 5.4",
    "step-5": "Step 5",
    "gemini-4-carbon": "Gemini 4 Carbon",
    "deepseek-flash": "DeepSeek Flash",
    "kimi-k3.1-pro": "Kimi K3.1 Pro",
    "gpt-6.2-astra": "GPT-6.2 Astra",
    "claude-opus-5-5": "Claude Opus 5.5",
}

TEXT = {
    "zh": {
        "title": "马力欧三关 · 自学习前后排名",
        "subtitle": "按自学习后得分排名（三关均分的算术平均 × 2，越高越好）",
        "frozen": "自学习后",
        "base": "自学习前（自己操作）",
        "delta": "Δ · 增幅排名",
        "leader": "成绩第一 · 增幅第一",
        "axis": "综合得分",
    },
    "en": {
        "title": "Super Mario Bros. · Before and after self-learning",
        "subtitle": "Ranked by post-learning score, 2× the mean of three stage means (higher is better)",
        "frozen": "After self-learning",
        "base": "Before (learner plays)",
        "delta": "Δ · gain rank",
        "leader": "First in score and gain",
        "axis": "Score",
    },
}

SURFACE = "#ffffff"
BLUE = "#1a15af"     # frozen retest
YELLOW = "#ffc71e"   # baseline
GRID = "#e4e5ec"
INK = "#1d1f2b"
INK_2 = "#5f6273"
FONT = "'PingFang SC','Hiragino Sans GB','Microsoft YaHei','Noto Sans CJK SC','Source Han Sans SC',system-ui,-apple-system,'Segoe UI',sans-serif"

W, ROW, BAR_H, GAP = 780, 52, 16, 2
LEFT, RIGHT_COL, TOP = 190, 116, 112
TICK_STEP = 10


def rows():
    groups = load_scores(CSV_PATH)
    data = []
    for model, phases in groups.items():
        base, _ = aggregate(phases["evaluation"])
        frozen, _ = aggregate(phases["blind"])
        data.append((frozen, base, model))
    return sorted(data, reverse=True)


def draw(lang, data):
    t = TEXT[lang]
    plot_w = W - LEFT - RIGHT_COL - 56
    peak = max(max(frozen, base) for frozen, base, _ in data)
    axis_max = max(TICK_STEP, TICK_STEP * ceil(peak / TICK_STEP))
    scale = plot_w / axis_max
    y_end = TOP + ROW * len(data)
    h = y_end + 60
    desc = "; ".join(f"{NAMES[m]}: {t['frozen']} {f:.2f}, {t['base']} {b:.2f}" for f, b, m in data)
    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{h}" viewBox="0 0 {W} {h}" '
        f'font-family="{FONT}" role="img" aria-labelledby="t d">',
        f'<title id="t">{escape(t["title"])}</title>',
        f'<desc id="d">{escape(desc)}</desc>',
        f'<rect width="{W}" height="{h}" rx="10" fill="{SURFACE}"/>',
        f'<text x="24" y="38" font-size="20" font-weight="600" fill="{INK}">{escape(t["title"])}</text>',
        f'<text x="24" y="62" font-size="13" fill="{INK_2}">{escape(t["subtitle"])}</text>',
    ]
    # Legend
    lx = 24
    for color, label in ((BLUE, t["frozen"]), (YELLOW, t["base"])):
        out.append(f'<rect x="{lx}" y="78" width="12" height="12" fill="{color}"/>')
        out.append(f'<text x="{lx + 18}" y="89" font-size="12" fill="{INK}">{escape(label)}</text>')
        lx += 18 + 13 * len(label) * (1 if lang == "zh" else 0.55) + 22
    out.append(f'<text x="{W - 24}" y="{TOP - 10}" font-size="12" fill="{INK_2}" text-anchor="end">{t["delta"]}</text>')
    for v in range(0, axis_max + 1, TICK_STEP):
        x = LEFT + v * scale
        out.append(f'<line x1="{x:.1f}" y1="{TOP - 4}" x2="{x:.1f}" y2="{y_end}" stroke="{GRID}" stroke-width="1"/>')
        out.append(f'<text x="{x:.1f}" y="{y_end + 18}" font-size="12" fill="{INK_2}" text-anchor="middle">{v}</text>')
    out.append(f'<text x="{LEFT + plot_w / 2:.1f}" y="{y_end + 40}" font-size="12" fill="{INK_2}" text-anchor="middle">{escape(t["axis"])}</text>')

    gains = [frozen - base for frozen, base, _ in data]
    rank, prev = 0, None
    for i, (frozen, base, model) in enumerate(data):
        rank = i + 1 if prev is None or frozen < prev else rank
        prev = frozen
        cy = TOP + ROW * i + ROW / 2
        yb = cy - BAR_H - GAP / 2
        yy = cy + GAP / 2
        delta = frozen - base
        gain_rank = 1 + sum(gain > delta for gain in gains)
        leader = rank == 1 and gain_rank == 1
        name_y = cy - 3 if leader else cy + 5
        out.append("<g>")
        out.append(f"<title>#{rank} {escape(NAMES[model])} · {escape(t['frozen'])} {frozen:.2f} · "
                   f"{escape(t['base'])} {base:.2f} · {t['delta']} {delta:+.2f} · #{gain_rank}</title>")
        out.append(f'<text x="24" y="{cy + 5:.1f}" font-size="14" font-weight="600" fill="{INK_2}">{rank}</text>')
        out.append(f'<text x="{LEFT - 12}" y="{name_y:.1f}" font-size="14" fill="{INK}" text-anchor="end">{escape(NAMES[model])}</text>')
        if leader:
            out.append(f'<text x="{LEFT - 12}" y="{cy + 14:.1f}" font-size="11" fill="{INK}" text-anchor="end">{t["leader"]}</text>')
        out.append(f'<rect x="{LEFT}" y="{yb:.1f}" width="{frozen * scale:.1f}" height="{BAR_H}" fill="{BLUE}"/>')
        out.append(f'<rect x="{LEFT}" y="{yy:.1f}" width="{base * scale:.1f}" height="{BAR_H}" fill="{YELLOW}"/>')
        out.append(f'<text x="{LEFT + frozen * scale + 6:.1f}" y="{yb + 12.5:.1f}" font-size="12.5" font-weight="600" fill="{INK}">{frozen:.2f}</text>')
        out.append(f'<text x="{LEFT + base * scale + 6:.1f}" y="{yy + 12.5:.1f}" font-size="12" fill="{INK_2}">{base:.2f}</text>')
        arrow = "▲" if delta > 0 else "▼" if delta < 0 else "–"
        out.append(f'<text x="{W - 24}" y="{cy + 5:.1f}" font-size="13" fill="{INK}" text-anchor="end">'
                   f'<tspan fill="{INK_2}" font-size="10">{arrow} </tspan>{delta:+.2f}<tspan fill="{INK_2}" font-size="11"> · #{gain_rank}</tspan></text>')
        if i:
            out.append(f'<line x1="24" y1="{cy - ROW / 2:.1f}" x2="{W - 24}" y2="{cy - ROW / 2:.1f}" stroke="{GRID}" stroke-width="0.6" stroke-dasharray="2 3"/>')
        out.append("</g>")
    out.append("</svg>")
    return "\n".join(out) + "\n"


def main():
    data = rows()
    for lang in TEXT:
        path = HERE / f"ranking-{lang}.svg"
        path.write_text(draw(lang, data), encoding="utf-8")
        print(path)


if __name__ == "__main__":
    main()
