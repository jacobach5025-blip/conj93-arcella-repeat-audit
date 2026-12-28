#!/usr/bin/env python3
# 업데이트: 2026-12-28 16:31 KST
"""03_make_fig2_ladder.py — Figure 2 for the #93 audit.

Five arms x 5 models = 25 AF3 models (+ sixth condition p021970_domain_only, 172 aa, seed 93007 = 30 models):
  p021970_full_apo   P021970 full-length apo (seed 93001)
  p021970_helixswap  P021970 20 helix units reordered (seed 93002)
  p021970_arrayshuffle P021970 array residues shuffled (seed 93003)
  p027270_full_apo   independent homolog P027270 full-length apo (seed 93004)
  p027270_helixswap  P027270 13 helix units reordered (seed 93005)
  p021970_domain_only P027970 WYR domain alone (residues 336-507, 172 aa; seed 93007) — no array

Panels: (A) array pLDDT, (B) domain pLDDT (6 conditions incl. domain-only),
(C) PAE array-array median, (D) PAE domain-domain median (6 conditions),
(E) per-residue pLDDT profiles (P021970 arms), (F) array pLDDT vs PAE array-array ladder scatter (25 array models).

Reads results/verified_numbers.json + results/residue_profiles.json; writes
figures/fig2_3arm_plddt_and_pae_ladder.{png,pdf}.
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
PROF = json.load(open(os.path.join(RES, "residue_profiles.json")))
ROWS = D["models"]
RM = D["ranges_means"]

ORDER = ["p021970_full_apo", "p021970_helixswap", "p021970_arrayshuffle", "p027270_full_apo", "p027270_helixswap"]
ORDER6 = ORDER + ["p021970_domain_only"]
COL = {
    "p021970_full_apo": "#1F5F8B",
    "p021970_helixswap": "#5B9EC0",
    "p021970_arrayshuffle": "#B04A32",
    "p027270_full_apo": "#2B6654",
    "p027270_helixswap": "#6FA287",
    "p021970_domain_only": "#8C6A2C",
}
LAB = {
    "p021970_full_apo": "P021970\nfull apo\n(93001)",
    "p021970_helixswap": "P021970\nhelix-swap\n(93002)",
    "p021970_arrayshuffle": "P021970\narray-shuffle\n(93003)",
    "p027270_full_apo": "P027270\nfull apo\n(93004)",
    "p027270_helixswap": "P027270\nhelix-swap\n(93005)",
    "p021970_domain_only": "P021970\ndomain-only\n(93007)",
}
SHORT = {"p021970_full_apo": "full apo", "p021970_helixswap": "helix-swap",
         "p021970_arrayshuffle": "array-shuffle", "p027270_full_apo": "P027270 apo",
         "p027270_helixswap": "P027270 helix-swap", "p021970_domain_only": "domain-only"}


def vals(cond, key):
    return np.array([r[key] for r in ROWS if r["key"] == cond], dtype=float)


def jitter(n, seed):
    return np.random.default_rng(seed).uniform(-0.12, 0.12, n)


def strip_panel(ax, key, ylabel, title, ylim, fmt="{:.2f}", guide=None, guide_lab=None, order=None):
    order = ORDER if order is None else order
    for i, cond in enumerate(order):
        v = vals(cond, key)
        if len(v) == 0 or np.all(np.isnan(v)):
            continue
        x = i + jitter(len(v), 100 + i)
        ax.scatter(x, v, s=46, color=COL[cond], edgecolors="white", linewidths=0.8, zorder=4)
        ax.plot([i - 0.21, i + 0.21], [v.mean()] * 2, color=COL[cond], lw=2.6, zorder=5)
        ymax = v.max()
        ax.text(i, ymax + 0.025 * (ylim[1] - ylim[0]), f"{fmt.format(v.min())}–{fmt.format(v.max())}",
                ha="center", va="bottom", fontsize=6.8, color="#222222")
    if guide is not None:
        ax.axhline(guide, color="#888888", ls=":", lw=1.0)
        ax.text(0.015, guide + 0.015 * (ylim[1] - ylim[0]), guide_lab, fontsize=6.1, color="#666666",
                transform=ax.get_yaxis_transform())
    ax.set_xticks(range(len(order)))
    ax.set_xticklabels([LAB[c] for c in order], fontsize=5.9)
    ax.set_ylabel(ylabel, fontsize=8.0)
    ax.set_title(title, loc="left", fontweight="bold", fontsize=9.1)
    ax.set_ylim(*ylim)
    ax.grid(axis="y", alpha=0.16)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)


fig, axes = plt.subplots(2, 3, figsize=(14.0, 8.8))
fig.subplots_adjust(left=0.055, right=0.985, top=0.895, bottom=0.115, wspace=0.28, hspace=0.42)

# ---- A: array pLDDT
ax = axes[0, 0]
strip_panel(ax, "plddt_array", "array pLDDT (residue mean of all-atom)",
            "A  Array pLDDT — collapse only after residue shuffle", (38, 94), "{:.2f}")
ax.annotate("−27.7 vs full apo\n(mean 74.7 → 47.1)", xy=(2, 47.2), xytext=(0.40, 50.5),
            fontsize=6.2, color="#B04A32", ha="left",
            arrowprops=dict(arrowstyle="->", color="#B04A32", lw=1.1))
ax.annotate("P027270: +8.5 vs P021970\n(82.63–83.68)", xy=(3, 82.6), xytext=(1.72, 59.5),
            fontsize=6.2, color="#2B6654", ha="left",
            arrowprops=dict(arrowstyle="->", color="#2B6654", lw=1.1))
ax.annotate("helix-swap −3.5\n(79.51–80.09)", xy=(4, 80.1), xytext=(3.02, 89.5),
            fontsize=6.1, color="#4F8A6E", ha="left",
            arrowprops=dict(arrowstyle="->", color="#4F8A6E", lw=1.1))
ax.text(0.985, 0.03, "domain-only (93007): no array", transform=ax.transAxes, ha="right", va="bottom",
        fontsize=5.7, color="#8C6A2C")

# ---- B: domain pLDDT (6 conditions incl. domain-only)
ax = axes[0, 1]
strip_panel(ax, "plddt_domain", "domain pLDDT", "B  Domain pLDDT — all arms; isolated −5.2", (74, 93), "{:.2f}", order=ORDER6)
ax.annotate("isolated domain −5.2 vs full apo\n(81.19–82.08 vs 85.88–87.31; 5/5)", xy=(5, 82.0), xytext=(1.9, 76.6),
            fontsize=6.0, color="#8C6A2C", ha="left",
            arrowprops=dict(arrowstyle="->", color="#8C6A2C", lw=1.1))

# ---- C: PAE array-array median
ax = axes[0, 2]
strip_panel(ax, "pae_arr_arr_median", "PAE array–array median (Å, lower = tighter)",
            "C  Array PAE — order-dependent ladder (2 homologs)", (8, 34), "{:.2f}")
ax.annotate("+5.4 Å\norder swap", xy=(1, 27.5), xytext=(0.30, 30.8), fontsize=6.1, color="#1F5F8B",
            arrowprops=dict(arrowstyle="->", color="#1F5F8B", lw=1.1))
ax.annotate("+7.7 Å\nfull collapse", xy=(2, 29.7), xytext=(1.40, 32.4), fontsize=6.1, color="#B04A32",
            arrowprops=dict(arrowstyle="->", color="#B04A32", lw=1.1))
ax.annotate("12.70 Å (5/5)\n−9.5 Å vs P021970", xy=(3, 12.7), xytext=(0.30, 14.2), fontsize=6.1, color="#2B6654",
            arrowprops=dict(arrowstyle="->", color="#2B6654", lw=1.1))
ax.annotate("+8.7 Å helix-swap\n(21.30–21.50 Å; 5/5)", xy=(4, 21.4), xytext=(2.35, 16.8), fontsize=6.1, color="#4F8A6E",
            arrowprops=dict(arrowstyle="->", color="#4F8A6E", lw=1.1))

# ---- D: PAE domain-domain median (6 conditions incl. domain-only)
ax = axes[1, 0]
strip_panel(ax, "pae_dom_dom_median", "PAE domain–domain median (Å, lower = tighter)",
            "D  Domain PAE — 3.0–4.0 Å vs isolated 7.5–8.4 Å", (2.4, 9.4), "{:.2f}", order=ORDER6)
ax.annotate("isolated domain +4.4–5.4 Å\n(internal cohesion needs array/linker)", xy=(5, 8.0), xytext=(1.55, 6.25),
            fontsize=6.0, color="#8C6A2C", ha="left",
            arrowprops=dict(arrowstyle="->", color="#8C6A2C", lw=1.1))

# ---- E: per-residue pLDDT profiles (P021970 three arms)
ax = axes[1, 1]
res = np.arange(1, 508)
for cond in ["p021970_full_apo", "p021970_helixswap", "p021970_arrayshuffle"]:
    p = PROF[cond]
    m = np.array(p["plddt_mean"])
    lo = np.array(p["plddt_min"])
    hi = np.array(p["plddt_max"])
    ax.plot(res, m, color=COL[cond], lw=1.5, label=SHORT[cond])
    ax.fill_between(res, lo, hi, color=COL[cond], alpha=0.13, lw=0)
ax.axvspan(1, 300, color="#1F5F8B", alpha=0.04)
ax.axvspan(301, 334, color="#8A97A8", alpha=0.18)
ax.axvspan(335, 507, color="#C8A45C", alpha=0.10)
for xb in (300.5, 334.5):
    ax.axvline(xb, color="#666666", lw=0.8, ls="--")
ax.text(150, 25, "array (1–300)", ha="center", fontsize=6.6, color="#1F5F8B")
ax.text(317, 20, "linker", ha="center", fontsize=6.0, color="#54657A", rotation=90, va="bottom")
ax.text(421, 40, "WYR domain (335–507)", ha="center", fontsize=6.6, color="#8A6A2C")
ax.set_xlim(1, 507)
ax.set_ylim(15, 112)
ax.set_xlabel("P021970 residue (1-based)", fontsize=7.6)
ax.set_ylabel("per-residue pLDDT (mean; band = min–max over 5 models)", fontsize=7.4)
ax.set_title("E  Per-residue pLDDT — array collapse vs retained domain", loc="left", fontweight="bold", fontsize=9.1)
ax.grid(alpha=0.14)
for s in ("top", "right"):
    ax.spines[s].set_visible(False)
ax.legend(fontsize=5.9, frameon=False, loc="upper left", ncol=1)

# ---- F: ladder scatter — array pLDDT vs PAE array-array (all 25 models)
ax = axes[1, 2]
for cond in ORDER:
    vx = vals(cond, "plddt_array")
    vy = vals(cond, "pae_arr_arr_median")
    ax.scatter(vx, vy, s=58, color=COL[cond], edgecolors="white", linewidths=0.8, zorder=4,
               label=LAB[cond].replace("\n", " "))
    cx, cy = vx.mean(), vy.mean()
    ax.scatter([cx], [cy], marker="X", s=90, color=COL[cond], edgecolors="black", linewidths=0.5, zorder=5)
    # range box
    ax.add_patch(plt.Rectangle((vx.min(), vy.min()), vx.max() - vx.min(), vy.max() - vy.min(),
                               fill=False, ec=COL[cond], lw=0.8, ls=":", alpha=0.8))
ax.annotate("P021970 full apo\n74.7 / 22.1 Å", xy=(74.7, 22.1), xytext=(51.5, 24.9), fontsize=6.1, color="#1F5F8B",
            arrowprops=dict(arrowstyle="->", color="#1F5F8B", lw=1.0))
ax.annotate("helix-swap\n75.6 / 27.5 Å", xy=(75.6, 27.5), xytext=(56.5, 28.7), fontsize=6.1, color="#3F7FAF",
            arrowprops=dict(arrowstyle="->", color="#3F7FAF", lw=1.0))
ax.annotate("array-shuffle\n47.1 / 29.7 Å", xy=(47.1, 29.7), xytext=(43.6, 32.0), fontsize=6.1, color="#B04A32",
            arrowprops=dict(arrowstyle="->", color="#B04A32", lw=1.0))
ax.annotate("P027270 full apo\n83.3 / 12.7 Å", xy=(83.3, 12.7), xytext=(64.0, 10.9), fontsize=6.1, color="#2B6654",
            arrowprops=dict(arrowstyle="->", color="#2B6654", lw=1.0))
ax.annotate("P027270 helix-swap\n79.9 / 21.4 Å", xy=(79.8, 21.4), xytext=(61.5, 17.4), fontsize=6.1, color="#4F8A6E",
            arrowprops=dict(arrowstyle="->", color="#4F8A6E", lw=1.0))
ax.set_xlim(40, 90)
ax.set_ylim(9.5, 33.5)
ax.set_xlabel("array pLDDT (mean per residue)", fontsize=7.8)
ax.set_ylabel("PAE array–array median (Å)", fontsize=7.8)
ax.set_title("F  Ladder: array pLDDT vs PAE array–array", loc="left",
             fontweight="bold", fontsize=9.1)
ax.grid(alpha=0.14)
for s in ("top", "right"):
    ax.spines[s].set_visible(False)
ax.legend(fontsize=5.3, frameon=False, loc="lower left", handletextpad=0.3)
ax.text(0.985, 0.965, "domain-only (93007, no array): dom pLDDT 81.19–82.08,\nPAE dom–dom 7.50–8.40 Å — see Fig. 4",
        transform=ax.transAxes, ha="right", va="top", fontsize=5.5, color="#8C6A2C",
        bbox=dict(boxstyle="round,pad=0.28", fc="#FBF6EC", ec="#D8C49A", lw=0.6))

fig.suptitle("AF3 #93 — 6 conditions × 5 models = 30 models (template-free): P021970 3-arm ladder + P027270 full apo / helix-swap + P021970 domain-only",
             fontsize=9.8, fontweight="bold", y=0.972)
fig.text(0.5, 0.035,
         "Each point = one AF3 model (5 per condition, one seed per condition = pseudo-replicates; bar = mean; range labelled). Blocks (1-based): P021970 array 1–300 / linker 301–334 / domain 335–507; "
         "P027270 array 3–198 / linker 199–235 / domain 236–427; domain-only = P021970 336–507 (172 aa, block 1–172).\nAll 30 models: chain A = input sequence (507 / 427 / 172 aa), 0 templates directories, 0 _ma_template rows, has_clash = 0.0.\nMean pLDDT P027270 full apo: array 83.3 / linker 80.2 / domain 81.9; helix-swap: 79.9 / 79.0 / 82.9. Source: results/verified_numbers.json (models, ranges_means); per-residue profiles: results/residue_profiles.json.",
         ha="center", va="center", fontsize=5.5, color="#555555", linespacing=1.35)

out = os.path.join(FIG, "fig2_3arm_plddt_and_pae_ladder")
fig.savefig(out + ".png", dpi=300)
fig.savefig(out + ".pdf")
print("wrote", out + ".png / .pdf")
