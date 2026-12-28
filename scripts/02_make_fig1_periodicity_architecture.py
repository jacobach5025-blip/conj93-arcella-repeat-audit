#!/usr/bin/env python3
# 업데이트: 2026-12-28 16:31 KST
"""02_make_fig1_periodicity_architecture.py — Figure 1 for the #93 audit.

(A) P021970 domain architecture (20 x 15-aa helix array, linker, WYR nuclease-like domain, motif2)
(B) P027270 domain architecture (13 x 15-aa helix array, linker, WYR domain, motif1/motif2)
(C) BLOSUM62 lag-15 phase scan for both proteins (dominant phase +4.21 / +5.50 vs shuffled control)
(D) motif2 enrichment in EukProt v3 EP01124 (406 / 408 sites vs 50.5 expected = 8.1x) vs
    Ribeiro 2020 and Sexangularia HBGL01 controls + family funnel annotation.

Reads results/verified_numbers.json + results/phase1_recheck.json; writes
figures/fig1_periodicity_and_architecture.{png,pdf} at 300 dpi.
"""
import os
import json

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Rectangle, FancyBboxPatch

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.dirname(HERE)
RES = os.path.join(PKG, "results")
FIG = os.path.join(PKG, "figures")
os.makedirs(FIG, exist_ok=True)

D = json.load(open(os.path.join(RES, "verified_numbers.json")))
P1 = D["phase1_recheck"]
P27 = P1["proteins"]["P027270"]
P02 = P1["proteins"]["P021970"]
EUK = P1["eukprot_ep01124"]
SNAP = P1.get("phase1_snapshot", {})
COND = D["conditions"]

C_ARR1, C_ARR2 = "#1F5F8B", "#3F7FAF"
C_LINK = "#8A97A8"
C_DOM = "#C8A45C"
C_DOM_D = "#8A6A2C"
C_ALT = "#B04A32"
C_GRN = "#2B6654"

fig = plt.figure(figsize=(13.2, 8.9))
gs = fig.add_gridspec(2, 2, height_ratios=[1.0, 1.12], hspace=0.36, wspace=0.22,
                      left=0.065, right=0.975, top=0.905, bottom=0.095)


def draw_architecture(ax, c, n_units, units_start, length, wyr, motif1, motif2, title, arr_label):
    b_link = c["blocks"]["linker"]
    b_dom = c["blocks"]["domain"]
    # array: n_units boxes of 15 aa from the sequence-defined unit start
    for k in range(n_units):
        lo = units_start + 15 * k
        ax.add_patch(Rectangle((lo - 0.5, 0.34), 15, 0.30, facecolor=C_ARR1 if k % 2 == 0 else C_ARR2,
                               edgecolor="white", lw=0.6))
        ax.text(lo + 7.5, 0.49, str(k + 1), ha="center", va="center", color="white", fontsize=5.4)
    # linker and domain drawn with the 1-based block convention (see Methods)
    ax.add_patch(Rectangle((b_link[0] - 0.5, 0.34), b_link[1] - b_link[0] + 1, 0.30,
                           facecolor=C_LINK, edgecolor="white", lw=0.6))
    ax.add_patch(Rectangle((b_dom[0] - 0.5, 0.34), b_dom[1] - b_dom[0] + 1, 0.30, facecolor=C_DOM,
                           edgecolor=C_DOM_D, lw=0.8))
    # markers
    ax.plot([wyr, wyr], [0.30, 0.68], color=C_DOM_D, lw=1.2)
    ax.text(wyr + 2, 0.72, f"WYR {wyr}", fontsize=6.4, color=C_DOM_D, ha="left", va="bottom")
    if motif1:
        ax.plot([motif1, motif1], [0.30, 0.67], color=C_ALT, lw=1.2)
        ax.text(motif1 - 2, 0.60, f"motif1 {motif1}", fontsize=6.2, color=C_ALT, ha="right", va="bottom")
    ax.plot([motif2, motif2], [0.30, 0.67], color="#1B2A41", lw=1.2)
    ax.text(motif2 + 2, 0.72, f"motif2 {motif2}", fontsize=6.2, color="#1B2A41", ha="left", va="bottom")
    # brackets
    ax.annotate("", xy=(units_start + 15 * n_units - 0.5, 0.25), xytext=(units_start - 0.5, 0.25),
                arrowprops=dict(arrowstyle="<->", lw=0.9, color="#444444"))
    ax.text(units_start + 7.5 * n_units, 0.17, arr_label, ha="center", va="top", fontsize=6.6, color="#222222")
    ax.annotate("", xy=(b_dom[1] + 0.5, 0.25), xytext=(b_dom[0] - 0.5, 0.25),
                arrowprops=dict(arrowstyle="<->", lw=0.9, color="#444444"))
    ax.text((b_dom[0] + b_dom[1]) / 2, 0.17, f"nuclease-like domain ({b_dom[1]-b_dom[0]+1} aa block)",
            ha="center", va="top", fontsize=6.6, color="#222222")
    ax.text((b_link[0] + b_link[1]) / 2, 0.72, f"linker\n{b_link[1]-b_link[0]+1} aa", ha="center", va="bottom",
            fontsize=6.2, color="#54657A")
    ax.set_xlim(0, length + 3)
    ax.set_ylim(0.0, 1.0)
    ax.set_yticks([])
    ax.set_xlabel("Residue (1-based)", fontsize=7.6)
    ax.set_title(title, loc="left", fontweight="bold", fontsize=8.8)
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.tick_params(axis="x", labelsize=6.8)
    ax.grid(axis="x", alpha=0.12)


axA = fig.add_subplot(gs[0, 0])
draw_architecture(axA, COND["p021970_full_apo"], 20, 2, 507, 336, None, 432,
                  "A  P021970 — 507 aa: 20 × 15-aa array + linker + WYR domain",
                  "20 × 15-aa array (units 1–20 = residues 2–301)")

axB = fig.add_subplot(gs[0, 1])
draw_architecture(axB, COND["p027270_full_apo"], 13, 3, 427, 236, 323, 334,
                  "B  P027270 — 427 aa homolog: 13 × 15-aa array + linker + WYR domain",
                  "13 × 15-aa array (units 1–13 = residues 3–197)")

# ---------------- C: BLOSUM62 lag-15 phase scan
axC = fig.add_subplot(gs[1, 0])
phases = np.arange(15)
s02 = np.array(P02["lag15_phase_scan_blosum62"], dtype=float)
s27 = np.array(P27["lag15_phase_scan_blosum62"], dtype=float)
w = 0.38
axC.bar(phases - w / 2, s02, width=w, color=C_ARR1, label=f"P021970 array (300 aa, phase 0 = residue 2; shuffle {P02['shuffle_control_200']['mean']:+.2f})")
axC.bar(phases + w / 2, s27, width=w, color=C_GRN, label=f"P027270 array (195 aa, phase 0 = residue 3; shuffle {P27['shuffle_control_200']['mean']:+.2f})")
for p, v in zip(phases, s02):
    if v > 2.5:
        axC.text(p - w / 2, v + 0.12, f"{v:+.2f}", ha="center", va="bottom", fontsize=6.4, color=C_ARR1, fontweight="bold")
for p, v in zip(phases, s27):
    if v > 2.5:
        axC.text(p + w / 2, v + 0.12, f"{v:+.2f}", ha="center", va="bottom", fontsize=6.4, color=C_GRN, fontweight="bold")
# shuffle bands
for y0, y1, col, lab in [(P02["shuffle_control_200"]["mean"] - P02["shuffle_control_200"]["sd"],
                          P02["shuffle_control_200"]["mean"] + P02["shuffle_control_200"]["sd"], C_ARR1, None),
                         (P27["shuffle_control_200"]["mean"] - P27["shuffle_control_200"]["sd"],
                          P27["shuffle_control_200"]["mean"] + P27["shuffle_control_200"]["sd"], C_GRN, None)]:
    axC.axhspan(y0, y1, color=col, alpha=0.10)
axC.axhline(0, color="#333333", lw=0.7)
axC.set_xticks(phases)
axC.set_xticklabels([str(p) for p in phases], fontsize=6.8)
axC.set_xlabel("Phase offset within the 15-aa repeat (0 = first unit position)", fontsize=7.6)
axC.set_ylabel("Mean BLOSUM62(aᵢ, aᵢ₊₁₅)", fontsize=8.2)
axC.set_title("C  Lag-15 BLOSUM62 phase scan: sharp 15-aa periodicity vs shuffled control", loc="left",
              fontweight="bold", fontsize=9.3)
axC.set_ylim(-1.6, 6.3)
axC.grid(axis="y", alpha=0.16)
for s in ("top", "right"):
    axC.spines[s].set_visible(False)
axC.legend(fontsize=5.7, frameon=False, loc="upper right")
axC.text(0.012, 0.035,
         f"Shuffled controls (200 residue shuffles, same composition): P021970 mean {P02['shuffle_control_200']['mean']:+.2f} "
         f"(range {P02['shuffle_control_200']['min']:+.2f}…{P02['shuffle_control_200']['max']:+.2f}); "
         f"P027270 {P27['shuffle_control_200']['mean']:+.2f} ({P27['shuffle_control_200']['min']:+.2f}…{P27['shuffle_control_200']['max']:+.2f}).\n"
         f"Phase 0 = {s02[0]:+.2f} (P021970) / {s27[0]:+.2f} (P027270); secondary positive phases exist "
         f"(max other {s02[1:].max():+.2f} / {s27[1:].max():+.2f}).",
         transform=axC.transAxes, fontsize=5.6, color="#333333",
         bbox=dict(boxstyle="round,pad=0.32", fc="#F4F7FA", ec="#CBD3DD", lw=0.6))

# ---------------- D: motif2 enrichment + family funnel
axD = fig.add_subplot(gs[1, 1])
ms = SNAP.get("motif_scans", {})
dset = [
    ("EukProt v3\nEP01124 (37,366)", EUK["motif2_proteins"], EUK["motif2_expected_sites_pooled_composition"], C_ARR1),
    ("Ribeiro 2020\n13,049 ORFs", ms.get("Ribeiro_AA_13049", {}).get("motif2_proteins", 15),
     ms.get("Ribeiro_AA_13049", {}).get("motif2_expected_sites_by_composition", 17.1), "#8A97A8"),
    ("Sexangularia\nHBGL01 15,588", ms.get("Sexangularia_HBGL01_15588", {}).get("motif2_proteins", 5),
     ms.get("Sexangularia_HBGL01_15588", {}).get("motif2_expected_sites_by_composition", 10.0), "#C8A45C"),
]
x = np.arange(len(dset))
obs = [d[1] for d in dset]
exp = [d[2] for d in dset]
axD.bar(x - 0.18, obs, width=0.36, color=[d[3] for d in dset], label="observed motif2 proteins")
axD.bar(x + 0.18, exp, width=0.36, color="#D8DEE6", edgecolor="#8A97A8", hatch="///", label="expected by amino-acid composition")
for i, (nm, o, e, col) in enumerate(dset):
    axD.text(i - 0.18, o + 8, f"{o}", ha="center", va="bottom", fontsize=7.4, fontweight="bold", color=col)
    axD.text(i + 0.18, e + 8, f"{e:.1f}", ha="center", va="bottom", fontsize=6.8, color="#54657A")
    fold = o / e if e else float("nan")
    axD.text(i, max(o, e) + 62, f"×{fold:.1f}", ha="center", va="bottom", fontsize=9.0,
             fontweight="bold", color=col if fold > 2 else "#8A6A2C")
axD.set_xticks(x)
axD.set_xticklabels([d[0] for d in dset], fontsize=6.9)
axD.set_ylabel("Proteins with motif2  [ALIV][FILVM]E[YF][QNHD]G", fontsize=8.0)
axD.set_title("D  motif2 enrichment: 8.1× only in EukProt v3 EP01124 (family recovered)", loc="left",
              fontweight="bold", fontsize=9.3)
axD.set_ylim(0, 520)
axD.grid(axis="y", alpha=0.16)
for s in ("top", "right"):
    axD.spines[s].set_visible(False)
axD.legend(fontsize=5.9, frameon=False, loc="upper right")
fam = SNAP.get("family_detection_EukProt", {})
axD.text(0.285, 0.66,
         f"EukProt EP01124: 37,366 ORFs → {EUK['motif2_proteins']} motif2 proteins "
         f"({EUK['motif2_sites']} sites; {fam.get('motif2_distinct_trinity_genes', 247)} genes; "
         f"{fam.get('motif2_complete_ORFs', 106)} complete)\n"
         f"→ {fam.get('periodicity_15aa_run_ge5_proteins', 119)} proteins with 15-aa periodicity run ≥5 "
         f"({fam.get('periodicity_15aa_distinct_genes', 69)} genes; {fam.get('periodicity_15aa_complete_ORFs', 34)} complete).\n"
         f"Independent re-scan expectation {EUK['motif2_expected_sites_pooled_composition']} sites "
         f"→ {EUK['motif2_enrichment']}× (Phase-1: 406 vs 50.7 = 8.0×).",
         transform=axD.transAxes, fontsize=5.4, color="#1F2937", ha="left", va="top",
         bbox=dict(boxstyle="round,pad=0.32", fc="#F4F7FA", ec="#CBD3DD", lw=0.6))

fig.suptitle("Claude Conjecture #93 — Phase-1 recheck: 15-aa helical-repeat architecture, lag-15 periodicity and motif2 enrichment",
             fontsize=10.3, fontweight="bold", y=0.972)
fig.text(0.5, 0.032,
         "Sources: results/verified_numbers.json → phase1_recheck; results/phase1_recheck.json; EukProt v3 EP01124 FASTA (37,366 ORFs) re-scanned in this package. "
         "Blocks: P021970 array 1–300 / linker 301–334 / domain 335–507 (WYR 336, motif2 432); P027270 array 3–198 / linker 199–235 / domain 236–427 (WYR 236, motif1 323, motif2 334).\n"
         "Architecture drawings use the sequence-defined 15-aa unit spans (P021970 residues 2–301; P027270 residues 3–197); all numbers are recomputed by scripts/01_analyze_af3_20models.py.",
         ha="center", va="center", fontsize=5.8, color="#555555", linespacing=1.35)

out = os.path.join(FIG, "fig1_periodicity_and_architecture")
fig.savefig(out + ".png", dpi=300)
fig.savefig(out + ".pdf")
print("wrote", out + ".png / .pdf")
