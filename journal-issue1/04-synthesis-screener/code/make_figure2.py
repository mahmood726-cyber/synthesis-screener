"""Figure 2: recall by run, results as obtained under each protocol first; post hoc corrections as diamonds."""
import json
import math
from pathlib import Path
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
BLUE, ORG, INK, MUTE, GRID = "#2a78d6", "#eb6834", "#0b0b0b", "#52514e", "#e4e3df"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9, "axes.edgecolor": MUTE, "text.color": INK, "xtick.color": MUTE, "savefig.dpi": 400})
def wil(k, n, z=1.959964):
    p = k / n; d = 1 + z * z / n; c = (p + z * z / (2 * n)) / d; h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return 100 * (c - h), 100 * min(1, c + h)
# label, kept (as recorded), included, kept after post hoc re-scoring
rows = [("A. Held-back reviews, narrow pools", 244, 252, 250), ("B. Same reviews, broad pools", 261, 267, 262),
        ("C. 20 new reviews, prompt 1", 164, 179, None), ("C. 20 new reviews, prompt 3", 166, 179, None),
        ("D. 25 new reviews, table-checked", 317, 320, None), ("E. Authors' own searches (7; 5 reused)", 82, 83, None),
        ("Heart sample 1 (40 reviews)", 175, 177, None), ("Heart sample 2 (40 reviews)", 155, 158, None)]
# later new reviews (Table 5), read from results/values.json
L = json.loads((Path(__file__).resolve().parents[1] / "results/values.json").read_text(encoding="utf-8"))["screen"]["later"]
rows += [("24 further reviews, first prompt", L["all"]["kept"], L["all"]["includes"], None),
         ("  without 3 suspect batches", L["without_faulty"]["kept"], L["without_faulty"]["includes"], None),
         ("24 further reviews, both prompts", L["all"]["both"], L["all"]["includes"], None)]
fig, ax = plt.subplots(figsize=(7, 5.2))
for s in ("top", "right", "left"): ax.spines[s].set_visible(False)
ax.tick_params(left=False); ax.grid(axis="x", color=GRID, lw=.7); ax.set_axisbelow(True)
for i, (name, k, n, corr) in enumerate(rows):
    y = len(rows) - 1 - i; lo, hi = wil(k, n); p = 100 * k / n
    ax.plot([lo, hi], [y, y], color=BLUE, lw=2); ax.plot(p, y, "s" if "further" in name or "suspect" in name else "o", color=BLUE, ms=7)
    if corr: ax.plot(100 * corr / n, y, "D", mfc="white", mec=ORG, mew=1.5, ms=6, zorder=4)
    ax.text(101.3, y, f"{k}/{n} ({p:.1f}%)", va="center", fontsize=8)
ax.axvline(99, color=INK, ls="--", lw=1); ax.text(98.8, len(rows) - .35, "99% goal", ha="right", va="bottom", fontsize=8)
ax.set_yticks(range(len(rows))); ax.set_yticklabels([r[0] for r in rows][::-1]); ax.set_xlim(82, 107); ax.set_ylim(-.6, len(rows) - .1)
ax.set_xticks(range(82, 101, 2)); ax.spines["bottom"].set_bounds(82, 100)
ax.set_xlabel("Included studies kept (%), with 95% Wilson interval")
ax.plot([], [], "o", color=BLUE, label="as obtained under the protocol"); ax.plot([], [], "D", mfc="white", mec=ORG, mew=1.5, label="corrected scoring (post hoc)")
ax.plot([], [], "s", color=BLUE, label="later new reviews (post hoc)")
ax.legend(loc="upper center", bbox_to_anchor=(.4, -.13), ncol=3, frameon=False, fontsize=8)
fig.savefig(Path(__file__).resolve().parents[1] / "figures/figure2_recall.png", bbox_inches="tight")
