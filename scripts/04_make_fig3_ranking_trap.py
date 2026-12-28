#!/usr/bin/env python3
# 업데이트: 2026-12-28 16:31 KST
"""04_make_fig3_ranking_trap.py — Figure 3 for the #93 audit: the AF3 ranking_score disorder trap.

(A) ranking_score vs fraction_disordered across the 25 models with the AF3 formula
    ranking_score = pTM + 0.5 × fraction_disordered (single chain, has_clash = 0)
(B) ranking_score vs array pLDDT: the three collapsed array-shuffle models m0–m2
    (array pLDDT 46.5–47.3) receive ranking_score 0.62–0.63, above all P021970 full-apo
    models (0.54–0.56) and all P027270 models (0.57–0.61).
(C) Per-model decomposition into pTM and the +0.5 × fraction_disordered bonus.
(D) Condition-level means: mean ranking_score vs mean array pLDDT (dual axis).

Reads results/verified_numbers.json; writes figures/fig3_ranking_score_disorder_trap.{png,pdf}.
"""
import os
import json

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.dirname(HERE)
RES = os.path.join(PKG, "results")
FIG = os.path.join(PKG, "figures")
os.makedirs(FIG, exist_ok=True)

D = json.load(open(os.path.join(RES, "verified_numbers.json")))
TRAP = D["ranking_trap"]
RM = D["ranges_means"]

ORDER = ["p021970_full_apo", "p021970_helixswap", "p021970_arrayshuffle", "p027270_full_apo", "p027270_helixswap"]
ROWS = [r for r in D["models"] if r["key"] in ORDER]  # 25 array-bearing models; domain-only (5) excluded (no array pLDDT)
COL = {
    "p021970_full_apo": "#1F5F8B",
    "p021970_helixswap": "#5B9EC0",
    "p021970_arrayshuffle": "#B04A32",
    "p027270_full_apo": "#2B6654",
    "p027270_helixswap": "#6FA287",
}
LEG = {
    "p021970_full_apo": "P021970 full apo (93001)",
    "p021970_helixswap": "P021970 helix-swap (93002)",
    "p021970_arrayshuffle": "P021970 array-shuffle (93003)",
    "p027270_full_apo": "P027270 full apo (93004)",
    "p027270_helixswap": "P027270 helix-swap (93005)",
}
MK = {"p021970_full_apo": "o", "p021970_helixswap": "s", "p021970_arrayshuffle": "^",
      "p027270_full_apo": "D", "p027270_helixswap": "P"}


def sub(cond):
    return [r for r in ROWS if r["key"] == cond]


fig, axes = plt.subplots(2, 2, figsize=(13.2, 8.8))
fig.subplots_adjust(left=0.06, right=0.94, top=0.90, bottom=0.10, wspace=0.24, hspace=0.34)

# ---- A: ranking vs fraction_disordered
ax = axes[0, 0]
xs = np.linspace(0.12, 0.50, 50)
ax.plot(xs, 0.42 + 0.5 * xs, color="#8A97A8", ls="--", lw=1.0, zorder=1)
ax.plot(xs, 0.50 + 0.5 * xs, color="#2B6654", ls=":", lw=1.0, zorder=1)
ax.text(0.485, 0.42 + 0.5 * 0.485 - 0.012, "pTM 0.42 line", fontsize=5.8, color="#6B7A8C", ha="right")
ax.text(0.36, 0.50 + 0.5 * 0.36 + 0.006, "pTM 0.50 line", fontsize=5.8, color="#2B6654", ha="right")
for cond in ORDER:
    rows = sub(cond)
    ax.scatter([r["fraction_disordered"] for r in rows], [r["ranking_score"] for r in rows],
               s=62, marker=MK[cond], color=COL[cond], edgecolors="white", linewidths=0.7, zorder=4)
# highlight the three inverted array-shuffle models
ash = sub("p021970_arrayshuffle")
ax.scatter([r["fraction_disordered"] for r in ash[:3]], [r["ranking_score"] for r in ash[:3]],
           s=260, facecolors="none", edgecolors="#B04A32", linewidths=1.6, zorder=3)
ax.annotate("array-shuffle m0–m2\nfd 0.43–0.46 → rank 0.62–0.63\n(collapsed array: pLDDT 46.5–47.3)",
            xy=(0.44, 0.62), xytext=(0.295, 0.630), fontsize=6.2, color="#B04A32",
            arrowprops=dict(arrowstyle="->", color="#B04A32", lw=1.1))
ax.annotate("P021970 full apo\nfd 0.26–0.29 → rank 0.54–0.56", xy=(0.275, 0.553), xytext=(0.305, 0.510),
            fontsize=6.2, color="#1F5F8B", arrowprops=dict(arrowstyle="->", color="#1F5F8B", lw=1.0))
ax.annotate("P027270 full apo\nfd 0.15–0.22 → rank 0.57–0.61\nP027270 helix-swap\nfd 0.15–0.23 → rank 0.57–0.62", xy=(0.175, 0.605), xytext=(0.122, 0.652),
            fontsize=5.9, color="#2B6654", arrowprops=dict(arrowstyle="->", color="#2B6654", lw=1.0))
ax.text(0.485, 0.478, "symbols/colours as in panel B", ha="right", va="bottom", fontsize=5.5, color="#6B7A8C")
ax.set_xlabel("fraction_disordered (AF3 summary)", fontsize=7.8)
ax.set_ylabel("ranking_score (AF3 summary)", fontsize=7.8)
ax.set_title("A  ranking_score = pTM + 0.5 × fraction_disordered (single chain, has_clash 0)", loc="left",
             fontweight="bold", fontsize=8.8)
ax.set_xlim(0.12, 0.50)
ax.set_ylim(0.47, 0.70)
ax.grid(alpha=0.14)
for s in ("top", "right"):
    ax.spines[s].set_visible(False)
ax.text(0.015, 0.035, "formula residual across 25 models: max |residual| = 0.01 (summary rounded to 2 decimals).",
        transform=ax.transAxes, fontsize=5.6, color="#555555")

# ---- B: ranking vs array pLDDT
ax = axes[0, 1]
for cond in ORDER:
    rows = sub(cond)
    ax.scatter([r["plddt_array"] for r in rows], [r["ranking_score"] for r in rows],
               s=62, marker=MK[cond], color=COL[cond], edgecolors="white", linewidths=0.7, zorder=4, label=LEG[cond])
ax.axhline(0.56, color="#1F5F8B", ls=":", lw=1.0)
ax.axhline(0.62, color="#2B6654", ls=":", lw=1.0)
ax.axhline(0.61, color="#2B6654", ls=":", lw=0.8, alpha=0.5)
ax.text(41.5, 0.512, "dotted lines: max P021970 full-apo 0.56 (blue) · max P027270 helix-swap 0.62 (green; full apo 0.61)",
        fontsize=5.6, color="#54657A", ha="left")
ax.annotate("", xy=(47.6, 0.615), xytext=(57.5, 0.525),
            arrowprops=dict(arrowstyle="->", color="#B04A32", lw=1.3, ls="-"))
ax.text(41.5, 0.497, "ranking inversion: lower array confidence → higher ranking_score", fontsize=6.3,
        color="#B04A32", ha="left")
ax.annotate("P027270 full apo: best array\n(82.6–83.7), rank 0.57–0.61", xy=(83.0, 0.601), xytext=(60.0, 0.643),
            fontsize=6.1, color="#2B6654", arrowprops=dict(arrowstyle="->", color="#2B6654", lw=1.0))
ax.annotate("P027270 helix-swap\n(79.5–80.1), rank 0.57–0.62", xy=(79.8, 0.592), xytext=(62.5, 0.535),
            fontsize=6.1, color="#4F8A6E", arrowprops=dict(arrowstyle="->", color="#4F8A6E", lw=1.0))
ax.set_xlabel("array pLDDT (mean per residue)", fontsize=7.8)
ax.set_ylabel("ranking_score (AF3 summary)", fontsize=7.8)
ax.set_title("B  The trap: collapsed array-shuffle models outrank well-folded models", loc="left",
             fontweight="bold", fontsize=8.8)
ax.set_xlim(40, 90)
ax.set_ylim(0.47, 0.66)
ax.grid(alpha=0.14)
for s in ("top", "right"):
    ax.spines[s].set_visible(False)
ax.legend(fontsize=5.5, frameon=False, loc="lower right", handletextpad=0.3)

# ---- C: decomposition bars (pTM + 0.5 fd = ranking)
ax = axes[1, 0]
n = len(ROWS)
xx = np.arange(n)
base = np.array([r["ptm"] for r in ROWS])
bonus = np.array([0.5 * r["fraction_disordered"] for r in ROWS])
cols = [COL[r["key"]] for r in ROWS]
ax.bar(xx, base, width=0.78, color=cols, edgecolor="white", linewidth=0.5, label="pTM")
ax.bar(xx, bonus, bottom=base, width=0.78, color=cols, alpha=0.45, hatch="////", edgecolor="white",
       linewidth=0.5, label="+ 0.5 × fraction_disordered")
for i, r in enumerate(ROWS):
    ax.text(i, r["ranking_score"] + 0.006, f"{r['ranking_score']:.2f}", ha="center", va="bottom", fontsize=5.4)
ax.axhline(0.56, color="#1F5F8B", ls="--", lw=0.9)
ax.text(n - 0.5, 0.566, "0.56", ha="right", fontsize=5.9, color="#1F5F8B")
# group separators and labels
for gx in (4.5, 9.5, 14.5, 19.5):
    ax.axvline(gx, color="#CBD3DD", lw=0.8)
grp_lab = ["P021970\nfull apo", "P021970\nhelix-swap", "P021970\narray-shuffle", "P027270\nfull apo", "P027270\nhelix-swap"]
for k, gl in enumerate(grp_lab):
    ax.text(k * 5 + 2, 0.668, gl, ha="center", va="bottom", fontsize=5.7,
            color=COL[ORDER[k]], fontweight="bold")
ax.text(0.005, 0.985, "solid = pTM base   ·   hatched = + 0.5 × fraction_disordered",
        transform=ax.transAxes, fontsize=5.8, color="#333333", va="top")
ax.set_xticks(xx)
ax.set_xticklabels([f"m{r['model']}" for r in ROWS], fontsize=4.9)
ax.set_ylim(0, 0.72)
ax.set_ylabel("ranking_score", fontsize=7.8)
ax.set_title("C  Decomposition: pTM base + disorder bonus (one bar = one AF3 model)", loc="left",
             fontweight="bold", fontsize=8.8)
ax.grid(axis="y", alpha=0.14)
for s in ("top", "right"):
    ax.spines[s].set_visible(False)

# ---- D: condition-level means: ranking vs array pLDDT (dual axis)
ax = axes[1, 1]
xs = np.arange(len(ORDER))
mean_rank = [RM[c]["means"]["ranking_score"] for c in ORDER]
mean_plddt = [RM[c]["means"]["plddt_array"] for c in ORDER]
bars = ax.bar(xs, mean_rank, width=0.55, color=[COL[c] for c in ORDER], alpha=0.88,
              edgecolor="white", linewidth=0.8, label="mean ranking_score (left axis)")
for i, c in enumerate(ORDER):
    v = [r["ranking_score"] for r in sub(c)]
    ax.scatter(i + np.random.default_rng(7 + i).uniform(-0.14, 0.14, len(v)), v, s=22,
               color="#1B2A41", zorder=5, alpha=0.7)
    ax.text(i, mean_rank[i] + 0.008, f"{mean_rank[i]:.3f}", ha="center", va="bottom", fontsize=6.6, fontweight="bold")
ax.set_ylim(0, 0.88)
ax.set_ylabel("mean ranking_score (5 models)", fontsize=7.8)
ax.set_xticks(xs)
XL = {"p021970_full_apo": "P021970\nfull apo\n(93001)", "p021970_helixswap": "P021970\nhelix-swap\n(93002)",
      "p021970_arrayshuffle": "P021970\narray-shuffle\n(93003)", "p027270_full_apo": "P027270\nfull apo\n(93004)",
      "p027270_helixswap": "P027270\nhelix-swap\n(93005)"}
ax.set_xticklabels([XL[c] for c in ORDER], fontsize=5.5)
ax2 = ax.twinx()
ax2.plot(xs, mean_plddt, color="#1B2A41", marker="o", lw=1.6, ms=5, label="mean array pLDDT (right axis)")
for i, v in enumerate(mean_plddt):
    ax2.text(i + 0.02, v + 2.5, f"{v:.1f}", ha="center", va="bottom", fontsize=6.4, color="#1B2A41")
ax2.set_ylim(35, 100)
ax2.set_ylabel("mean array pLDDT (5 models)", fontsize=7.8)
ax.set_title("D  Condition means: ranking_score disagrees with array pLDDT", loc="left",
             fontweight="bold", fontsize=8.8)
ax.grid(axis="y", alpha=0.14)
for s in ("top",):
    ax.spines[s].set_visible(False)
ax2.spines["top"].set_visible(False)
h1, l1 = ax.get_legend_handles_labels()
h2, l2 = ax2.get_legend_handles_labels()
ax.legend(h1 + h2, l1 + l2, fontsize=5.5, frameon=False, loc="upper right")
ax.text(0.015, 0.985,
        f"array-shuffle mean ranking 0.576 > P021970 full apo 0.552,\n"
        f"but mean array pLDDT 47.1 vs 74.7.\n"
        f"P027270 full: rank 0.586, pLDDT 83.3; helix-swap: 0.590, pLDDT 79.9.",
        transform=ax.transAxes, fontsize=5.6, color="#333333", va="top",
        bbox=dict(boxstyle="round,pad=0.3", fc="#F4F7FA", ec="#CBD3DD", lw=0.6))

fig.suptitle("AF3 #93 — ranking_score disorder trap (25 array-bearing models of the 30-model set): collapsed array-shuffle m0–m2 score 0.62–0.63 above full-apo and P027270 models",
             fontsize=9.6, fontweight="bold", y=0.972)
fig.text(0.5, 0.034,
         "Formula source: Google DeepMind alphafold3 src/alphafold3/model/confidences.py — _IPTM_WEIGHT = 0.8, _FRACTION_DISORDERED_WEIGHT = 0.5, _CLASH_PENALIZATION_WEIGHT = 100.0; "
         "for single-chain jobs iptm is NaN so ranking_score = pTM + 0.5 × fraction_disordered − 100 × has_clash.\n"
         "All 25 array-bearing models has_clash = 0.0. The sixth condition (P021970 domain-only, 172 aa, 5 models: pTM 0.70–0.73, ranking 0.71–0.74, fraction_disordered 0.01–0.05, pLDDT 81.19–82.08) is well folded and sits above this inversion, not in it.\n"
         "Use region pLDDT and block PAE as fold-validity metrics, not the raw ranking_score. Source: results/verified_numbers.json → ranking_trap, models.",
         ha="center", va="center", fontsize=5.6, color="#555555", linespacing=1.35)

out = os.path.join(FIG, "fig3_ranking_score_disorder_trap")
fig.savefig(out + ".png", dpi=300)
fig.savefig(out + ".pdf")
print("wrote", out + ".png / .pdf")
