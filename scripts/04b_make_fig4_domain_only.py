#!/usr/bin/env python3
# 업데이트: 2026-12-28 16:31 KST
"""04b_make_fig4_domain_only.py — Figure 4 for the #93 audit.

The sixth-condition context: P021970 WYR domain-only construct (residues 336-507,
172 aa, seed 93007, 5 models) compared with the domain inside every full-length arm.

Panels: (A) domain pLDDT by condition (6 conditions incl. domain-only),
(B) PAE domain-domain median by condition, (C) pTM by condition,
(D) domain pLDDT vs PAE domain-domain scatter (all 30 models).

Reads results/verified_numbers.json; writes
figures/fig4_domain_only_stabilization.{png,pdf}.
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
ROWS = D["models"]
RM = D["ranges_means"]

ORDER6 = ["p021970_full_apo", "p021970_helixswap", "p021970_arrayshuffle",
          "p027270_full_apo", "p027270_helixswap", "p021970_domain_only"]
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


def vals(cond, key):
    return np.array([r[key] for r in ROWS if r["key"] == cond], dtype=float)


def jitter(n, seed):
    return np.random.default_rng(seed).uniform(-0.12, 0.12, n)


def strip_panel(ax, key, ylabel, title, ylim, fmt="{:.2f}"):
    for i, cond in enumerate(ORDER6):
        v = vals(cond, key)
        x = i + jitter(len(v), 200 + i)
        ax.scatter(x, v, s=46, color=COL[cond], edgecolors="white", linewidths=0.8, zorder=4)
        ax.plot([i - 0.21, i + 0.21], [v.mean()] * 2, color=COL[cond], lw=2.6, zorder=5)
        ax.text(i, v.max() + 0.025 * (ylim[1] - ylim[0]),
                f"{fmt.format(v.min())}–{fmt.format(v.max())}",
                ha="center", va="bottom", fontsize=6.6, color="#222222")
    ax.set_xticks(range(len(ORDER6)))
    ax.set_xticklabels([LAB[c] for c in ORDER6], fontsize=5.8)
    ax.set_ylabel(ylabel, fontsize=7.9)
    ax.set_title(title, loc="left", fontweight="bold", fontsize=9.0)
    ax.set_ylim(*ylim)
    ax.grid(axis="y", alpha=0.16)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)


fig, axes = plt.subplots(2, 2, figsize=(11.6, 8.0))
fig.subplots_adjust(left=0.07, right=0.985, top=0.895, bottom=0.115, wspace=0.25, hspace=0.42)

# A: domain pLDDT
ax = axes[0, 0]
strip_panel(ax, "plddt_domain", "domain pLDDT (mean of per-residue means)",
            "A  Domain pLDDT — isolated domain is −5.2 below the full-length domain", (76, 92))
ax.annotate("full-length domain stabilises\n85.88–87.31 vs isolated 81.19–82.08\n(5/5 separated; mean −5.2)", xy=(5, 82.0), xytext=(2.25, 77.2),
            fontsize=6.3, color="#8C6A2C", ha="left",
            arrowprops=dict(arrowstyle="->", color="#8C6A2C", lw=1.1))
ax.annotate("array-shuffle domain 79.92–81.44\n≈ isolated (not separated; 20/25)", xy=(2.05, 81.5), xytext=(2.75, 89.6),
            fontsize=6.0, color="#B04A32", ha="left",
            arrowprops=dict(arrowstyle="->", color="#B04A32", lw=1.0))

# B: PAE domain-domain
ax = axes[0, 1]
strip_panel(ax, "pae_dom_dom_median", "PAE domain–domain median (Å, lower = tighter)",
            "B  Domain–domain PAE — isolated domain is looser (+4.4–5.4 Å)", (2.4, 9.6))
ax.annotate("isolated 7.50–8.40 Å\nvs full apo 3.00–3.30 Å", xy=(5, 8.0), xytext=(2.4, 6.6),
            fontsize=6.3, color="#8C6A2C", ha="left",
            arrowprops=dict(arrowstyle="->", color="#8C6A2C", lw=1.1))

# C: pTM
ax = axes[1, 0]
strip_panel(ax, "ptm", "pTM (AF3 summary)", "C  pTM — isolated domain folds confidently (0.70–0.73)", (0.34, 0.84))
ax.annotate("pTM 0.70–0.73 (isolated)\nvs 0.41–0.43 (P021970 full apo)", xy=(5, 0.72), xytext=(0.06, 0.79),
            fontsize=6.2, color="#8C6A2C", ha="left")

# D: domain pLDDT vs PAE domain-domain scatter (all 30 models)
ax = axes[1, 1]
for cond in ORDER6:
    vx = vals(cond, "plddt_domain")
    vy = vals(cond, "pae_dom_dom_median")
    ax.scatter(vx, vy, s=58, color=COL[cond], edgecolors="white", linewidths=0.8, zorder=4,
               label=LAB[cond].replace("\n", " "))
    cx, cy = vx.mean(), vy.mean()
    ax.scatter([cx], [cy], marker="X", s=90, color=COL[cond], edgecolors="black", linewidths=0.5, zorder=5)
    ax.add_patch(plt.Rectangle((vx.min(), vy.min()), vx.max() - vx.min(), vy.max() - vy.min(),
                               fill=False, ec=COL[cond], lw=0.8, ls=":", alpha=0.8))
ax.annotate("P021970 full apo\n86.7 / 3.1 Å", xy=(86.7, 3.1), xytext=(83.0, 2.6), fontsize=6.1, color="#1F5F8B",
            arrowprops=dict(arrowstyle="->", color="#1F5F8B", lw=1.0))
ax.annotate("array-shuffle\n80.8 / 3.6 Å", xy=(80.8, 3.6), xytext=(78.1, 4.7), fontsize=6.1, color="#B04A32",
            arrowprops=dict(arrowstyle="->", color="#B04A32", lw=1.0))
ax.annotate("P027270 full apo\n81.9 / 4.0 Å", xy=(81.9, 4.0), xytext=(82.6, 4.9), fontsize=6.1, color="#2B6654",
            arrowprops=dict(arrowstyle="->", color="#2B6654", lw=1.0))
ax.annotate("P027270 helix-swap\n82.9 / 3.4 Å", xy=(82.9, 3.4), xytext=(85.0, 4.4), fontsize=6.1, color="#4F8A6E",
            arrowprops=dict(arrowstyle="->", color="#4F8A6E", lw=1.0))
ax.annotate("domain-only\n81.5 / 8.0 Å", xy=(81.5, 8.0), xytext=(82.5, 7.6), fontsize=6.2, color="#8C6A2C",
            arrowprops=dict(arrowstyle="->", color="#8C6A2C", lw=1.0))
ax.set_xlim(77.5, 89.5)
ax.set_ylim(2.2, 9.2)
ax.set_xlabel("domain pLDDT (mean per residue)", fontsize=7.8)
ax.set_ylabel("PAE domain–domain median (Å)", fontsize=7.8)
ax.set_title("D  Domain pLDDT vs domain–domain PAE — all 30 models", loc="left", fontweight="bold", fontsize=9.0)
ax.grid(alpha=0.14)
for s in ("top", "right"):
    ax.spines[s].set_visible(False)
ax.legend(fontsize=5.3, frameon=False, loc="upper left", handletextpad=0.3)

fig.suptitle("AF3 #93 — P021970 domain-only (172 aa, seed 93007, 5 models) vs the same WYR domain inside full-length arms (30 models total)",
             fontsize=9.8, fontweight="bold", y=0.972)
fig.text(0.5, 0.032,
         "Domain-only construct = P021970 residues 336–507 (172 aa, starts WYR; no array, no linker; template-free, chain A = input, has_clash 0.0). "
         "Isolated: pTM 0.70–0.73, ranking 0.71–0.74, fraction_disordered 0.01–0.05, pLDDT 81.19–82.08 (median 86.16–87.07), PAE dom–dom median 7.50–8.40 Å.\n"
         "Interpretation: the domain folds on its own, but the full-length array/linker context adds ~+5.2 pLDDT and lowers domain–domain PAE from 7.5–8.4 Å to 3.0–3.3 Å — indirect stabilisation by the original repeat array/linker. Source: results/verified_numbers.json.",
         ha="center", va="center", fontsize=5.2, color="#555555")

out = os.path.join(FIG, "fig4_domain_only_stabilization")
fig.savefig(out + ".png", dpi=300)
fig.savefig(out + ".pdf")
print("wrote", out + ".png / .pdf")
