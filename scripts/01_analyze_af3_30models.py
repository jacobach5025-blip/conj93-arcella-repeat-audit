#!/usr/bin/env python3
# 업데이트: 2026-12-28 16:31 KST
"""01_analyze_af3_30models.py — Claude Conjecture #93 (Arcella intermedia 15-aa helical-repeat
protein: P021970 three-arm ladder + P027270 full apo + P027270 helix-swap + P021970 domain-only
= 6 conditions x 5 models = 30 models).

Reads the raw AlphaFold Server (AF3) output folders under research/conjecture-93/ (read-only),
recomputes every reported metric from summary_confidences_*.json, full_data_*.json and
model_*.cif, re-verifies the packaged inputs (useStructureTemplate:false, 0 templates,
chain A = input sequence) and re-checks the Phase-1 sequence statistics (EukProt v3 EP01124).

Outputs (results/):
  verified_numbers.json   all per-model rows, per-condition ranges/means, comparisons,
                          ranking_score disorder-trap analysis, clash audit, Phase-1 recheck
  models_30.csv           one row per model (30 rows)
  comparisons.csv         pairwise range-separation comparison table
  phase1_recheck.json     independent Phase-1 recheck (motif2 enrichment, BLOSUM62 lag-15, etc.)
  residue_profiles.json   per-residue pLDDT mean/min/max for each of the 6 conditions

Usage:
  python3 scripts/01_analyze_af3_30models.py [--af3-root PATH] [--out-dir PATH]
"""
import argparse
import csv
import glob
import json
import os
import re
import statistics
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.dirname(HERE)
ROOT = os.path.dirname(os.path.dirname(PKG))
DEFAULT_AF3_ROOT = os.path.join(ROOT, "research", "conjecture-93")
UPDATE_TS = os.environ.get("CONJ93_UPDATE_TS") or "2026-12-28 16:31 KST"

AA3 = {
    "ALA": "A", "ARG": "R", "ASN": "N", "ASP": "D", "CYS": "C", "GLN": "Q", "GLU": "E",
    "GLY": "G", "HIS": "H", "ILE": "I", "LEU": "L", "LYS": "K", "MET": "M", "PHE": "F",
    "PRO": "P", "SER": "S", "THR": "T", "TRP": "W", "TYR": "Y", "VAL": "V",
}

# --------------------------------------------------------------------------- conditions
CONDITIONS = [
    dict(
        key="p021970_full_apo", folder="af3_p021970_full_apo",
        prefix="fold_af3_93_p021970_full_apo",
        job_name="AF3_93_P021970_full_apo", seed="93001",
        input_file="af3_93_p021970_full_apo.json",
        protein_id="P021970", accession="EP01124_Arcella_intermedia_P021970",
        length_aa=507,
        blocks={"array": [1, 300], "linker": [301, 334], "domain": [335, 507]},
        units_start_1based=2, n_units=20,
        wyr_1based=336, motif1_1based=None, motif2_1based=432,
        role="P021970 primary full-length apo (reference arm)",
        short="P021970 full apo",
    ),
    dict(
        key="p021970_helixswap", folder="af3_p021970_helixswap",
        prefix="fold_af3_93_p021970_helixswap",
        job_name="AF3_93_P021970_helixswap", seed="93002",
        input_file="af3_93_p021970_helixswap.json",
        protein_id="P021970", accession="EP01124_Arcella_intermedia_P021970",
        length_aa=507,
        blocks={"array": [1, 300], "linker": [301, 334], "domain": [335, 507]},
        units_start_1based=2, n_units=20,
        wyr_1based=336, motif1_1based=None, motif2_1based=432,
        role="P021970 helix-unit order swap (20 units, same multiset/composition)",
        short="P021970 helix-swap",
    ),
    dict(
        key="p021970_arrayshuffle", folder="af3_p021970_arrayshuffle",
        prefix="fold_af3_93_p021970_arrayshuffle",
        job_name="AF3_93_P021970_arrayshuffle", seed="93003",
        input_file="af3_93_p021970_arrayshuffle.json",
        protein_id="P021970", accession="EP01124_Arcella_intermedia_P021970",
        length_aa=507,
        blocks={"array": [1, 300], "linker": [301, 334], "domain": [335, 507]},
        units_start_1based=2, n_units=20,
        wyr_1based=336, motif1_1based=None, motif2_1based=432,
        role="P021970 array residue shuffle (same composition)",
        short="P021970 array-shuffle",
    ),
    dict(
        key="p027270_full_apo", folder="af3_p027270_full_apo",
        prefix="fold_af3_93_p027270_full_apo",
        job_name="AF3_93_P027270_full_apo", seed="93004",
        input_file="af3_93_p027270_full_apo.json",
        protein_id="P027270", accession="EP01124_Arcella_intermedia_P027270",
        length_aa=427,
        blocks={"array": [3, 198], "linker": [199, 235], "domain": [236, 427]},
        units_start_1based=3, n_units=13,
        wyr_1based=236, motif1_1based=323, motif2_1based=334,
        role="Independent second homolog P027270 full-length apo (13 x 15-aa array)",
        short="P027270 full apo",
    ),
    dict(
        key="p027270_helixswap", folder="af3_p027270_helixswap",
        prefix="fold_af3_93_p027270_helixswap",
        job_name="AF3_93_P027270_helixswap", seed="93005",
        input_file="af3_93_p027270_helixswap.json",
        protein_id="P027270", accession="EP01124_Arcella_intermedia_P027270",
        length_aa=427,
        blocks={"array": [3, 198], "linker": [199, 235], "domain": [236, 427]},
        units_start_1based=3, n_units=13,
        wyr_1based=236, motif1_1based=323, motif2_1based=334,
        role="P027270 helix-unit order swap (13 units, same multiset/composition)",
        short="P027270 helix-swap",
    ),
    dict(
        key="p021970_domain_only", folder="af3_p021970_domain_only",
        prefix="fold_af3_93_p021970_domain_only",
        job_name="AF3_93_P021970_domain_only", seed="93007",
        input_file="af3_93_p021970_domain_only.json",
        protein_id="P021970_domain", accession="EP01124_Arcella_intermedia_P021970[336:507]",
        length_aa=172,
        blocks={"array": None, "linker": None, "domain": [1, 172]},
        units_start_1based=None, n_units=0,
        wyr_1based=1, motif1_1based=None, motif2_1based=None,
        role="P021970 WYR nuclease-like domain alone (residues 336-507, 172 aa; no array, no linker)",
        short="P021970 domain-only",
    ),
]
COND_BY_KEY = {c["key"]: c for c in CONDITIONS}

# metrics summarised per condition (range = [min, max] over the 5 models)
SUMMARY_METRICS = [
    "ptm", "ranking_score", "fraction_disordered",
    "plddt_all", "plddt_array", "plddt_array_median", "plddt_linker", "plddt_domain", "plddt_domain_median",
    "pae_arr_arr_median", "pae_arr_arr_mean", "pae_dom_dom_median", "pae_dom_dom_mean",
    "pae_arr_dom_median", "pae_dom_arr_median", "pae_arr_dom_mean",
    "rg_array", "rg_domain", "rg_all", "array_end_to_end", "array_max_span",
    "array_contacts_8A", "array_domain_contacts_8A", "array_domain_min_heavy", "array_domain_min_CA",
    "nonlocal_sub2_pairs", "nonlocal_min_heavy",
]


# --------------------------------------------------------------------------- helpers
def sha256_file(path):
    import hashlib
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def load_fasta(path):
    """Return list of (header, sequence)."""
    out = []
    name, buf = None, []
    for line in open(path):
        line = line.rstrip("\n")
        if line.startswith(">"):
            if name is not None:
                out.append((name, "".join(buf)))
            name, buf = line[1:].strip(), []
        else:
            buf.append(line.strip())
    if name is not None:
        out.append((name, "".join(buf)))
    return out


def parse_cif(path):
    """Parse an AF3 model mmCIF (single chain protein). Returns (atoms, n_ma_template_lines)."""
    lines = open(path, "r").read().splitlines()
    n_ma_template = sum(1 for ln in lines if "_ma_template" in ln)
    cols = []
    i = 0
    while i < len(lines):
        if lines[i].startswith("_atom_site."):
            cols = []
            while i < len(lines) and lines[i].startswith("_atom_site."):
                cols.append(lines[i].strip().split(".")[1])
                i += 1
            break
        i += 1
    if not cols:
        raise ValueError(f"no _atom_site loop in {path}")
    idx = {c: k for k, c in enumerate(cols)}
    atoms = []
    while i < len(lines):
        ln = lines[i]
        if ln.startswith("ATOM") or ln.startswith("HETATM"):
            p = ln.split()
            atoms.append(dict(
                group=p[idx["group_PDB"]],
                elem=p[idx["type_symbol"]],
                atom=p[idx["label_atom_id"]].strip('"'),
                comp=p[idx["label_comp_id"]].strip('"'),
                chain=p[idx["label_asym_id"]].strip('"'),
                seq=int(p[idx["label_seq_id"]]),
                x=float(p[idx["Cartn_x"]]),
                y=float(p[idx["Cartn_y"]]),
                z=float(p[idx["Cartn_z"]]),
                b=float(p[idx["B_iso_or_equiv"]]),
            ))
        i += 1
    return atoms, n_ma_template


def residue_plddt(atoms):
    """Per-residue mean of all-atom pLDDT (B factor). Returns dict seq -> mean, and CA array."""
    acc = {}
    for a in atoms:
        acc.setdefault(a["seq"], []).append(a["b"])
    res = {k: float(np.mean(v)) for k, v in acc.items()}
    ca = {a["seq"]: a["b"] for a in atoms if a["atom"] == "CA"}
    res_ca = {k: float(np.mean([a["b"] for a in atoms if a["seq"] == k and a["atom"] == "CA"])) for k in res}
    return res, res_ca, ca


def region_mean(d, lo, hi):
    vals = [d[k] for k in range(lo, hi + 1) if k in d]
    return float(np.mean(vals))


def region_median(d, lo, hi):
    vals = [d[k] for k in range(lo, hi + 1) if k in d]
    return float(np.median(vals))


def block_median(pae, a0, a1, b0, b1):
    """Median of PAE block [rows a0..a1] x [cols b0..b1] (1-based inclusive)."""
    return float(np.median(pae[a0 - 1:a1, b0 - 1:b1]))


def block_mean(pae, a0, a1, b0, b1):
    return float(np.mean(pae[a0 - 1:a1, b0 - 1:b1]))


def structural_metrics(atoms, blocks, units_start, n_units):
    """Calpha geometry, array contacts, array-domain detachment, non-bonded heavy-atom scan."""
    ca = [a for a in atoms if a["atom"] == "CA"]
    ca.sort(key=lambda a: a["seq"])
    seq = np.array([a["seq"] for a in ca], dtype=np.int32)
    xyz = np.array([[a["x"], a["y"], a["z"]] for a in ca], dtype=np.float64)

    def rg_mask(mask):
        p = xyz[mask]
        c = p.mean(0)
        return float(np.sqrt(((p - c) ** 2).sum(1).mean()))

    d0, d1 = blocks["domain"]
    m_dom = (seq >= d0) & (seq <= d1)
    m_all = np.ones(len(seq), dtype=bool)
    D = xyz[m_dom]

    # heavy atoms (always needed for the non-bonded clash scan)
    heavy = [a for a in atoms if a["elem"] not in ("H", "D")]
    hseq = np.array([a["seq"] for a in heavy], dtype=np.int32)
    hxyz = np.array([[a["x"], a["y"], a["z"]] for a in heavy], dtype=np.float32)
    n = len(hseq)
    sub2 = 0
    min_nl = 999.0
    for st in range(0, n, 600):
        en = min(n, st + 600)
        diff = hxyz[st:en, None, :] - hxyz[None, :, :]
        d2 = np.einsum("ijk,ijk->ij", diff, diff)
        sd = np.abs(hseq[st:en, None] - hseq[None, :])
        mask = sd >= 2
        sub2 += int(((d2 < 4.0) & mask).sum())
        dm = np.where(mask, d2, 100.0)
        min_nl = min(min_nl, float(np.sqrt(dm.min())))
    sub2 //= 2

    if blocks["array"] is None:
        return dict(
            rg_array=None, rg_linker=None, rg_domain=rg_mask(m_dom), rg_all=rg_mask(m_all),
            array_end_to_end=None, array_max_span=None, array_contacts_8A=None,
            array_domain_contacts_8A=None, array_domain_min_CA=None, array_domain_min_heavy=None,
            nonlocal_sub2_pairs=sub2, nonlocal_min_heavy=min_nl,
        )

    a0, a1 = blocks["array"]
    l0, l1 = blocks["linker"]
    m_arr = (seq >= a0) & (seq <= a1)
    m_link = (seq >= l0) & (seq <= l1)
    P = xyz[m_arr]
    dd = np.linalg.norm(P[:, None, :] - P[None, :, :], axis=-1)
    sep = np.abs(np.arange(len(P))[:, None] - np.arange(len(P))[None, :])
    within = int(((dd < 8.0) & (sep >= 4)).sum() // 2)
    ad = np.linalg.norm(P[:, None, :] - D[None, :, :], axis=-1)
    ad_contacts = int((ad < 8.0).sum())
    ad_min_ca = float(ad.min())

    # heavy atoms of array vs domain (minimum distance)
    h_arr = np.array([[a["x"], a["y"], a["z"]] for a in heavy if a0 <= a["seq"] <= a1], dtype=np.float32)
    h_dom = np.array([[a["x"], a["y"], a["z"]] for a in heavy if d0 <= a["seq"] <= d1], dtype=np.float32)
    arr_dom_min = 999.0
    for st in range(0, len(h_arr), 400):
        diff = h_arr[st:st + 400, None, :] - h_dom[None, :, :]
        d2 = np.einsum("ijk,ijk->ij", diff, diff)
        arr_dom_min = min(arr_dom_min, float(np.sqrt(d2.min())))
    if len(h_arr) == 0 or len(h_dom) == 0:
        arr_dom_min = None

    return dict(
        rg_array=rg_mask(m_arr), rg_linker=rg_mask(m_link), rg_domain=rg_mask(m_dom), rg_all=rg_mask(m_all),
        array_end_to_end=float(np.linalg.norm(P[0] - P[-1])),
        array_max_span=float(dd.max()),
        array_contacts_8A=within,
        array_domain_contacts_8A=ad_contacts,
        array_domain_min_CA=ad_min_ca,
        array_domain_min_heavy=arr_dom_min,
        nonlocal_sub2_pairs=sub2,
        nonlocal_min_heavy=min_nl,
    )


def phase_scan_blosum62(seq, start0, n_res, lag=15):
    """Mean BLOSUM62(a_i, a_{i+lag}) for each phase offset within the n_res window starting at start0."""
    from Bio.Align import substitution_matrices
    m = substitution_matrices.load("BLOSUM62")
    arr = seq[start0:start0 + n_res]
    out = []
    for off in range(lag):
        vals = [float(m[arr[i]][arr[i + lag]]) for i in range(off, len(arr) - lag, lag)]
        out.append(round(sum(vals) / len(vals), 3) if vals else None)
    return out


def shuffle_lag15(seq, start0, n_res, n_shuffle=200, seed=93, lag=15):
    from Bio.Align import substitution_matrices
    import random
    m = substitution_matrices.load("BLOSUM62")
    arr = list(seq[start0:start0 + n_res])
    rng = random.Random(seed)
    vals = []
    L = len(arr) - lag
    for _ in range(n_shuffle):
        a = arr[:]
        rng.shuffle(a)
        vals.append(sum(float(m[a[i]][a[i + lag]]) for i in range(L)) / L)
    mu = sum(vals) / len(vals)
    sd = (sum((x - mu) ** 2 for x in vals) / len(vals)) ** 0.5
    return dict(n_shuffle=n_shuffle, seed=seed, mean=round(mu, 3), sd=round(sd, 3),
                min=round(min(vals), 3), max=round(max(vals), 3))


def compare(a_key, b_key, metric, models_by_key, higher="auto"):
    """5 vs 5 range comparison; exact permutation probability only when separated."""
    va = [m[metric] for m in models_by_key[a_key]]
    vb = [m[metric] for m in models_by_key[b_key]]
    ra = [min(va), max(va)]
    rb = [min(vb), max(vb)]
    if higher == "auto":
        higher = "a" if statistics.mean(va) >= statistics.mean(vb) else "b"
    if higher == "a":
        cross = sum(1 for x in va for y in vb if x > y)
        separated = min(va) > max(vb)
        direction = f"{a_key} > {b_key}"
    else:
        cross = sum(1 for x in va for y in vb if x < y)
        separated = max(va) < min(vb)
        direction = f"{b_key} > {a_key}"
    return dict(
        a=a_key, b=b_key, metric=metric,
        range_a=[round(ra[0], 4), round(ra[1], 4)], range_b=[round(rb[0], 4), round(rb[1], 4)],
        mean_a=round(float(statistics.mean(va)), 4), mean_b=round(float(statistics.mean(vb)), 4),
        direction=direction, separated=bool(separated),
        cross_pairs_of_25=int(cross),
        perm_p_two_sided=(round(2.0 / 252.0, 5) if separated else None),
        perm_p_note=("exact two-sided 2/252 = 0.00794 under exchangeability (only valid when separated)" if separated else None),
    )


# --------------------------------------------------------------------------- main
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--af3-root", default=DEFAULT_AF3_ROOT)
    ap.add_argument("--out-dir", default=os.path.join(PKG, "results"))
    args = ap.parse_args()
    AF3 = args.af3_root
    OUT = args.out_dir
    os.makedirs(OUT, exist_ok=True)
    INP = os.path.join(PKG, "inputs")

    # packaged input JSONs must exist
    packaged = {}
    for c in CONDITIONS:
        p = os.path.join(INP, c["input_file"])
        if not os.path.isfile(p):
            raise SystemExit(f"missing packaged input: {p}")
        packaged[c["key"]] = json.load(open(p))[0]
        seq = packaged[c["key"]]["sequences"][0]["proteinChain"]["sequence"]
        assert len(seq) == c["length_aa"], (c["key"], len(seq))

    # ---------------- input / template-free / chain verification + per-model metrics
    models = []
    input_checks = {}
    chain_verification = {"n_models_verified": 0, "all_verified": True, "n_models": 0, "per_condition": {}}
    ma_rows_total = 0
    n_template_dirs = 0
    residue_profiles_acc = {}
    helix_window_plddt = {}

    for c in CONDITIONS:
        key = c["key"]
        folder = os.path.join(AF3, c["folder"])
        if not os.path.isdir(folder):
            raise SystemExit(f"missing AF3 output folder: {folder}")
        jr_paths = glob.glob(os.path.join(folder, "fold_*_job_request.json"))
        if len(jr_paths) != 1:
            raise SystemExit(f"expected 1 job_request in {folder}, found {len(jr_paths)}")
        jr = json.load(open(jr_paths[0]))
        tdir = os.path.isdir(os.path.join(folder, "templates"))
        n_template_dirs += int(tdir)
        pseq = packaged[key]["sequences"][0]["proteinChain"]["sequence"]
        jr_ok = (jr == json.load(open(os.path.join(INP, c["input_file"]))))
        jr0 = jr[0]
        input_checks[key] = dict(
            input_file=c["input_file"],
            job_request_equals_packaged=bool(jr_ok),
            job_name=jr0.get("name"), seed=jr0.get("modelSeeds", [None])[0],
            useStructureTemplate=jr0["sequences"][0]["proteinChain"].get("useStructureTemplate"),
            count=jr0["sequences"][0]["proteinChain"].get("count"),
            protein_equals_input=bool(jr0["sequences"][0]["proteinChain"]["sequence"] == pseq),
            template_dir_present=bool(tdir),
            packaged_input_sha256=sha256_file(os.path.join(INP, c["input_file"])),
        )
        assert jr_ok and input_checks[key]["useStructureTemplate"] is False, key
        assert input_checks[key]["seed"] == c["seed"], (key, input_checks[key]["seed"])
        assert input_checks[key]["job_name"] == c["job_name"], (key, input_checks[key]["job_name"])

        cond_prof = []
        cond_units = []
        for i in range(5):
            sp = os.path.join(folder, f"{c['prefix']}_summary_confidences_{i}.json")
            fp = os.path.join(folder, f"{c['prefix']}_full_data_{i}.json")
            cp = os.path.join(folder, f"{c['prefix']}_model_{i}.cif")
            for p in (sp, fp, cp):
                if not os.path.isfile(p):
                    raise SystemExit(f"missing {p}")
            summ = json.load(open(sp))
            fd = json.load(open(fp))
            atoms, n_ma = parse_cif(cp)
            ma_rows_total += n_ma

            # --- chain / sequence verification from the mmCIF
            ca_atoms = sorted([a for a in atoms if a["atom"] == "CA"], key=lambda a: a["seq"])
            cif_seq = "".join(AA3.get(a["comp"], "X") for a in ca_atoms)
            chains = sorted(set(a["chain"] for a in atoms))
            seq_ids = [a["seq"] for a in ca_atoms]
            seq_ok = (cif_seq == pseq) and (len(ca_atoms) == c["length_aa"]) and (chains == ["A"]) \
                and (seq_ids == list(range(1, c["length_aa"] + 1)))
            pae = np.array(fd["pae"], dtype=np.float64)
            pae_ok = (pae.shape == (c["length_aa"], c["length_aa"])) and \
                     (list(fd["token_res_ids"]) == list(range(1, c["length_aa"] + 1)))
            tok_ok = set(fd["token_chain_ids"]) == {"A"} and set(fd["atom_chain_ids"]) == {"A"}
            sum_ok = summ.get("chain_ids") == ["A"] and summ.get("iptm") is None
            verified = bool(seq_ok and pae_ok and tok_ok and sum_ok and n_ma == 0)
            chain_verification["n_models"] += 1
            chain_verification["n_models_verified"] += int(verified)
            if not verified:
                chain_verification["all_verified"] = False
                raise SystemExit(f"chain verification failed: {key} m{i} seq_ok={seq_ok} pae_ok={pae_ok} tok_ok={tok_ok} sum_ok={sum_ok} n_ma={n_ma}")

            # --- pLDDT
            res, res_ca, ca_map = residue_plddt(atoms)
            arr_block = c["blocks"]["array"]
            link_block = c["blocks"]["linker"]
            d0, d1 = c["blocks"]["domain"]
            plddt_all = float(np.mean([res[k] for k in range(1, c["length_aa"] + 1)]))
            plddt_ca = float(np.mean([res_ca[k] for k in range(1, c["length_aa"] + 1)]))
            if arr_block is not None:
                b0, b1 = arr_block
                l0, l1 = link_block
                plddt_array = region_mean(res, b0, b1)
                plddt_array_median = region_median(res, b0, b1)
                plddt_linker = region_mean(res, l0, l1)
                pae_arr_arr_median = block_median(pae, b0, b1, b0, b1)
                pae_arr_arr_mean = block_mean(pae, b0, b1, b0, b1)
                pae_arr_dom_median = block_median(pae, b0, b1, d0, d1)
                pae_dom_arr_median = block_median(pae, d0, d1, b0, b1)
                pae_arr_dom_mean = block_mean(pae, b0, b1, d0, d1)
            else:
                plddt_array = plddt_array_median = plddt_linker = None
                pae_arr_arr_median = pae_arr_arr_mean = None
                pae_arr_dom_median = pae_dom_arr_median = pae_arr_dom_mean = None
            plddt_domain = region_mean(res, d0, d1)
            plddt_domain_median = region_median(res, d0, d1)

            # --- PAE block medians/means
            pae_dom_dom_median = block_median(pae, d0, d1, d0, d1)
            pae_dom_dom_mean = block_mean(pae, d0, d1, d0, d1)

            # --- structure
            sm = structural_metrics(atoms, c["blocks"], c["units_start_1based"], c["n_units"])

            # --- 15-residue window pLDDT over the sequence-defined units
            unit_vals = []
            if c["n_units"]:
                us = c["units_start_1based"]
                for k in range(c["n_units"]):
                    lo = us + 15 * k
                    hi = lo + 14
                    unit_vals.append(round(float(np.mean([res[s] for s in range(lo, hi + 1)])), 3))
            cond_units.append(unit_vals)

            def rnd(v):
                if v is None:
                    return None
                return round(float(v), 3) if isinstance(v, float) else v

            row = dict(
                key=key, model=i, seed=c["seed"], length_aa=c["length_aa"],
                ptm=float(summ["ptm"]), ranking_score=float(summ["ranking_score"]),
                fraction_disordered=float(summ["fraction_disordered"]), has_clash=float(summ["has_clash"]),
                plddt_all=round(plddt_all, 3), plddt_ca=round(plddt_ca, 3),
                plddt_array=rnd(plddt_array), plddt_array_median=rnd(plddt_array_median),
                plddt_linker=rnd(plddt_linker),
                plddt_domain=round(plddt_domain, 3), plddt_domain_median=round(plddt_domain_median, 3),
                pae_arr_arr_median=rnd(pae_arr_arr_median), pae_arr_arr_mean=rnd(pae_arr_arr_mean),
                pae_dom_dom_median=round(pae_dom_dom_median, 3), pae_dom_dom_mean=round(pae_dom_dom_mean, 3),
                pae_arr_dom_median=rnd(pae_arr_dom_median), pae_dom_arr_median=rnd(pae_dom_arr_median),
                pae_arr_dom_mean=rnd(pae_arr_dom_mean),
                **{k: (round(float(v), 3) if isinstance(v, float) else v) for k, v in sm.items()},
                ma_template_rows=int(n_ma),
                chain_verified=bool(verified),
            )
            models.append(row)
            cond_prof.append({k: res[k] for k in range(1, c["length_aa"] + 1)})

        helix_window_plddt[key] = cond_units
        # residue profile: mean/min/max over the 5 models
        L = c["length_aa"]
        mat = np.array([[p[k] for k in range(1, L + 1)] for p in cond_prof], dtype=np.float64)
        residue_profiles_acc[key] = dict(
            length=L,
            plddt_mean=[round(float(x), 2) for x in mat.mean(0)],
            plddt_min=[round(float(x), 2) for x in mat.min(0)],
            plddt_max=[round(float(x), 2) for x in mat.max(0)],
        )

    # ---------------- composition / swap checks from packaged inputs
    def seq_of(k):
        return packaged[k]["sequences"][0]["proteinChain"]["sequence"]

    from collections import Counter
    full = seq_of("p021970_full_apo")
    hs = seq_of("p021970_helixswap")
    ash = seq_of("p021970_arrayshuffle")
    p27 = seq_of("p027270_full_apo")
    p27hs = seq_of("p027270_helixswap")
    f_units = [full[1 + 15 * i:1 + 15 * (i + 1)] for i in range(20)]
    h_units = [hs[1 + 15 * i:1 + 15 * (i + 1)] for i in range(20)]
    perm = [f_units.index(u) + 1 for u in h_units]
    unit_multiset_equal = Counter(f_units) == Counter(h_units) and sorted(f_units) == sorted(h_units)
    outside_equal_hs = (full[:1] == hs[:1]) and (full[301:] == hs[301:])
    outside_equal_ash = (full[:1] == ash[:1]) and (full[301:] == ash[301:])
    n_diff_ash_inside = sum(1 for a, b in zip(full[1:301], ash[1:301]) if a != b)
    p27_units = [p27[2 + 15 * i:2 + 15 * (i + 1)] for i in range(13)]
    p27h_units = [p27hs[2 + 15 * i:2 + 15 * (i + 1)] for i in range(13)]
    p27_perm = [p27_units.index(u) + 1 for u in p27h_units] if all(u in p27_units for u in p27h_units) else None
    n_diff_p27hs_inside = sum(1 for a, b in zip(p27[2:197], p27hs[2:197]) if a != b)
    domain_only = seq_of("p021970_domain_only")
    composition_checks = dict(
        composition_equal_full_vs_helixswap=bool(Counter(full) == Counter(hs)),
        composition_equal_full_vs_arrayshuffle=bool(Counter(full) == Counter(ash)),
        composition_equal_p027270_full_vs_helixswap=bool(Counter(p27) == Counter(p27hs)),
        helixswap_unit_multiset_equal=bool(unit_multiset_equal),
        helixswap_unit_order_permutation_1based=perm,
        helixswap_outside_array_identical=bool(outside_equal_hs),
        arrayshuffle_outside_array_identical=bool(outside_equal_ash),
        arrayshuffle_diff_positions_inside_array=n_diff_ash_inside,
        arrayshuffle_array_length=300,
        p027270_helixswap_unit_multiset_equal=bool(Counter(p27_units) == Counter(p27h_units)),
        p027270_helixswap_unit_order_permutation_1based=p27_perm,
        p027270_helixswap_outside_array_identical=bool(p27[:2] == p27hs[:2] and p27[197:] == p27hs[197:]),
        p027270_helixswap_diff_positions_inside_array=n_diff_p27hs_inside,
        p027270_length=len(p27),
        p027270_motif1_1based=[m.start() + 1 for m in re.finditer(r"E[LMIVF]D[IVL]", p27)],
        p027270_motif2_1based=[m.start() + 1 for m in re.finditer(r"[ALIV][FILVM]E[YF][QNHD]G", p27)],
        p021970_motif2_1based=[m.start() + 1 for m in re.finditer(r"[ALIV][FILVM]E[YF][QNHD]G", full)],
        p021970_motif1_1based=[m.start() + 1 for m in re.finditer(r"E[LMIVF]D[IVL]", full)],
        domain_only_equals_p021970_336_to_507=bool(domain_only == full[335:507]),
        domain_only_length=len(domain_only),
        domain_only_first3=domain_only[:3],
    )

    # ---------------- per-condition ranges / means
    models_by_key = {c["key"]: [m for m in models if m["key"] == c["key"]] for c in CONDITIONS}
    ranges_means = {}
    for c in CONDITIONS:
        rows = models_by_key[c["key"]]
        rng, mean, med = {}, {}, {}
        for k in SUMMARY_METRICS:
            v = [r[k] for r in rows]
            if any(x is None for x in v):
                rng[k] = None
                mean[k] = None
                med[k] = None
                continue
            rng[k] = [min(v), max(v)]
            mean[k] = round(float(np.mean(v)), 4)
            med[k] = round(float(np.median(v)), 4)
        ranges_means[c["key"]] = dict(ranges=rng, means=mean, medians=med,
                                      n_models=len(rows), seed=c["seed"])

    # ---------------- pairwise comparisons
    comps = []
    for a, b, metrics in [
        ("p021970_full_apo", "p021970_helixswap",
         ["plddt_array", "plddt_domain", "plddt_linker", "pae_arr_arr_median", "pae_dom_dom_median", "ptm", "ranking_score", "rg_array", "array_max_span"]),
        ("p021970_full_apo", "p021970_arrayshuffle",
         ["plddt_array", "plddt_domain", "plddt_linker", "pae_arr_arr_median", "pae_dom_dom_median", "ptm", "ranking_score", "rg_array", "array_max_span"]),
        ("p021970_helixswap", "p021970_arrayshuffle",
         ["plddt_array", "plddt_domain", "plddt_linker", "pae_arr_arr_median", "pae_dom_dom_median", "ptm", "ranking_score", "rg_array"]),
        ("p027270_full_apo", "p021970_full_apo",
         ["plddt_array", "plddt_domain", "plddt_linker", "pae_arr_arr_median", "pae_dom_dom_median", "ptm", "ranking_score", "rg_array"]),
        ("p027270_full_apo", "p021970_helixswap",
         ["plddt_array", "pae_arr_arr_median", "plddt_domain"]),
        ("p027270_full_apo", "p021970_arrayshuffle",
         ["plddt_array", "pae_arr_arr_median", "plddt_domain"]),
        ("p027270_full_apo", "p027270_helixswap",
         ["plddt_array", "plddt_domain", "plddt_linker", "pae_arr_arr_median", "pae_dom_dom_median", "ptm", "ranking_score", "rg_array"]),
        ("p021970_full_apo", "p021970_domain_only",
         ["plddt_domain", "plddt_domain_median", "pae_dom_dom_median", "ptm", "ranking_score", "fraction_disordered", "rg_domain"]),
        ("p021970_helixswap", "p021970_domain_only",
         ["plddt_domain", "pae_dom_dom_median", "ptm"]),
        ("p021970_arrayshuffle", "p021970_domain_only",
         ["plddt_domain", "pae_dom_dom_median", "ptm", "ranking_score"]),
        ("p027270_full_apo", "p021970_domain_only",
         ["plddt_domain", "pae_dom_dom_median", "ptm", "ranking_score"]),
        ("p027270_helixswap", "p021970_domain_only",
         ["plddt_domain", "pae_dom_dom_median", "ptm", "ranking_score"]),
    ]:
        for mt in metrics:
            comps.append(compare(a, b, mt, models_by_key))

    # ---------------- ranking_score disorder trap
    trap_rows = []
    for m in models:
        pred = m["ptm"] + 0.5 * m["fraction_disordered"] - 100.0 * m["has_clash"]
        trap_rows.append(dict(
            key=m["key"], model=m["model"], ptm=m["ptm"], fraction_disordered=m["fraction_disordered"],
            ranking_score=m["ranking_score"], predicted_ptm_plus_half_fd=round(pred, 4),
            residual=round(m["ranking_score"] - pred, 4), plddt_array=m["plddt_array"],
            plddt_domain=m["plddt_domain"],
        ))
    fd = np.array([m["fraction_disordered"] for m in models])
    rk = np.array([m["ranking_score"] for m in models])
    pa = np.array([m["plddt_array"] for m in models if m["plddt_array"] is not None], dtype=float)
    rk_pa = np.array([m["ranking_score"] for m in models if m["plddt_array"] is not None], dtype=float)
    corr_fd_rk = float(np.corrcoef(fd, rk)[0, 1])
    corr_pa_rk = float(np.corrcoef(pa, rk_pa)[0, 1])
    pa_fd_pairs = [(m["plddt_array"], m["fraction_disordered"], m["ranking_score"], m["ptm"]) for m in models if m["plddt_array"] is not None]
    pa_arr = np.array([x[0] for x in pa_fd_pairs], dtype=float)
    rk_arr = np.array([x[2] for x in pa_fd_pairs], dtype=float)

    ash_rows = models_by_key["p021970_arrayshuffle"]
    full_rows = models_by_key["p021970_full_apo"]
    p27_rows = models_by_key["p027270_full_apo"]
    p27h_rows = models_by_key["p027270_helixswap"]
    hs_rows = models_by_key["p021970_helixswap"]
    do_rows = models_by_key["p021970_domain_only"]
    max_full_rank = max(m["ranking_score"] for m in full_rows)
    max_p27_rank = max(m["ranking_score"] for m in p27_rows)
    max_p27h_rank = max(m["ranking_score"] for m in p27h_rows)
    min_do_rank = min(m["ranking_score"] for m in do_rows)
    max_do_rank = max(m["ranking_score"] for m in do_rows)
    inv_full = [m["model"] for m in ash_rows if m["ranking_score"] > max_full_rank]
    inv_p27 = [m["model"] for m in ash_rows if m["ranking_score"] > max_p27_rank]
    inv_p27h = [m["model"] for m in ash_rows if m["ranking_score"] > max_p27h_rank]
    mean_rank = {c["key"]: round(float(np.mean([m["ranking_score"] for m in models_by_key[c["key"]]])), 4) for c in CONDITIONS}
    mean_ptm = {c["key"]: round(float(np.mean([m["ptm"] for m in models_by_key[c["key"]]])), 4) for c in CONDITIONS}
    mean_fd = {c["key"]: round(float(np.mean([m["fraction_disordered"] for m in models_by_key[c["key"]]])), 4) for c in CONDITIONS}

    ranking_trap = dict(
        formula="ranking_score = pTM + 0.5*fraction_disordered - 100*has_clash (single-chain AF3: ipTM is NaN so 0.8*ipTM+0.2*pTM collapses to pTM; Google DeepMind alphafold3 src/alphafold3/model/confidences.py)",
        formula_source="https://github.com/google-deepmind/alphafold3/blob/main/src/alphafold3/model/confidences.py (_IPTM_WEIGHT=0.8, _FRACTION_DISORDERED_WEIGHT=0.5, _CLASH_PENALIZATION_WEIGHT=100.0; get_ranking_score falls back to pTM when iptm is NaN)",
        max_abs_residual=round(float(max(abs(r["residual"]) for r in trap_rows)), 4),
        pearson_r_fraction_disordered_vs_ranking=round(corr_fd_rk, 4),
        pearson_r_array_plddt_vs_ranking=round(corr_pa_rk, 4),
        per_model=trap_rows,
        mean_ranking_by_condition=mean_rank,
        mean_ptm_by_condition=mean_ptm,
        mean_fraction_disordered_by_condition=mean_fd,
        arrayshuffle_models_outranking_all_p021970_full_apo=inv_full,
        arrayshuffle_models_outranking_all_p027270_full_apo=inv_p27,
        arrayshuffle_models_outranking_all_p027270_helixswap=inv_p27h,
        max_ranking_full_apo=max_full_rank, max_ranking_p027270=max_p27_rank, max_ranking_p027270_helixswap=max_p27h_rank,
        min_ranking_domain_only=min_do_rank, max_ranking_domain_only=max_do_rank,
        arrayshuffle_outranks_domain_only=bool(all(m["ranking_score"] > max_do_rank for m in ash_rows)),
        arrayshuffle_m0_to_m2_ranking=[m["ranking_score"] for m in ash_rows[:3]],
        arrayshuffle_m3_to_m4_ranking=[m["ranking_score"] for m in ash_rows[3:]],
        arrayshuffle_m0_to_m2_fraction_disordered=[m["fraction_disordered"] for m in ash_rows[:3]],
        arrayshuffle_m3_to_m4_fraction_disordered=[m["fraction_disordered"] for m in ash_rows[3:]],
        note=("The raw AF3 ranking_score is maximised by disorder (0.5 x fraction_disordered). "
              "In these 30 single-chain models the three collapsed P021970 array-shuffle models m0-m2 "
              "(fraction_disordered 0.43-0.46, array pLDDT 46.5-47.3) receive ranking_score 0.62-0.63, "
              "above every P021970 full-apo model (0.54-0.56), every P027270 full-apo model "
              "(0.57-0.61, array pLDDT 82.6-83.7) and every P027270 helix-swap model (0.57-0.62); "
              "only the domain-only arm, which is genuinely well folded (pTM 0.70-0.73, pLDDT 81.2-82.1, "
              "fraction_disordered 0.01-0.05, ranking 0.71-0.74), scores higher. "
              "ranking_score must not be read as fold validity; use region pLDDT and block PAE."),
    )

    # ---------------- clash audit
    nonlocal_sub2_models = sum(1 for m in models if m["nonlocal_sub2_pairs"] > 0)
    clash_audit = dict(
        n_models_has_clash_0=int(sum(1 for m in models if m["has_clash"] == 0.0)),
        n_models_total=len(models),
        n_models_with_nonlocal_sub2A_pairs=int(nonlocal_sub2_models),
        total_nonlocal_sub2A_pairs=int(sum(m["nonlocal_sub2_pairs"] for m in models)),
        nonlocal_min_heavy_range=[round(min(m["nonlocal_min_heavy"] for m in models), 3),
                                  round(max(m["nonlocal_min_heavy"] for m in models), 3)],
        note=("Unlike Conjecture #202 (has_clash=0.0 yet 29/35 models had heavy-atom overlaps <2.0 A), "
              "none of these 30 single-chain models has a non-bonded (|seqdiff|>=2) heavy-atom pair <2.0 A; "
              "the has_clash=0.0 flag is consistent with the coordinates here."),
    )

    # ---------------- Phase-1 recheck
    ep = os.path.join(AF3, "data", "eukprot", "EP01124_Arcella_intermedia.fasta")
    phase1 = dict(update=UPDATE_TS, source=str(os.path.relpath(ep, ROOT)))
    if os.path.isfile(ep):
        faa = load_fasta(ep)
        mot1 = re.compile(r"E[LMIVF]D[IVL]")
        mot2 = re.compile(r"[ALIV][FILVM]E[YF][QNHD]G")
        comp = Counter()
        n1 = n2 = n2site = 0
        total_chars = 0
        for _, s in faa:
            total_chars += len(s)
            s = s.rstrip("*")
            comp.update(s)
            if mot1.search(s):
                n1 += 1
            hits = mot2.findall(s)
            if hits:
                n2 += 1
                n2site += len(hits)
        tot = sum(comp.values())
        f = {k: v / tot for k, v in comp.items()}
        p = ((f["A"] + f["L"] + f["I"] + f["V"]) * (f["F"] + f["I"] + f["L"] + f["V"] + f["M"]) *
             f["E"] * (f["Y"] + f["F"]) * (f["Q"] + f["N"] + f["H"] + f["D"]) * f["G"])
        positions = sum(max(0, len(s.rstrip("*")) - 4) for _, s in faa)
        exp_sites = p * positions
        phase1["eukprot_ep01124"] = dict(
            n_proteins=len(faa), total_aa=tot, total_chars_including_stop=total_chars,
            motif1_proteins=n1, motif2_proteins=n2, motif2_sites=n2site,
            motif2_expected_sites_pooled_composition=round(exp_sites, 2),
            motif2_enrichment=round(n2site / exp_sites, 2),
            note=("Independent re-scan of the EukProt v3 EP01124 FASTA (37,366 ORFs); Phase-1 report gave "
                  "406 proteins and expectation 50.7 (8.0x). total_aa excludes terminal stop symbols "
                  "(total_chars_including_stop includes them)."),
        )
        seqmap = {}
        for h, s in faa:
            if "P021970" in h:
                seqmap["P021970"] = (h.split()[0], s.rstrip("*"))
            if "P027270" in h:
                seqmap["P027270"] = (h.split()[0], s.rstrip("*"))
        for pid, (acc, s) in seqmap.items():
            arr_start = 1 if pid == "P021970" else 2       # 0-based start of the 15-aa units
            nres = 300 if pid == "P021970" else 195
            scan = phase_scan_blosum62(s, arr_start, nres)
            shuf = shuffle_lag15(s, arr_start, nres, n_shuffle=200, seed=93 if pid == "P021970" else 932)
            units = [s[arr_start + 15 * i:arr_start + 15 * (i + 1)] for i in range(nres // 15)]
            phase1.setdefault("proteins", {})[pid] = dict(
                accession=acc, length_aa=len(s),
                wyr_1based=s.find("WYR") + 1,
                motif1_1based=[m.start() + 1 for m in re.finditer(r"E[LMIVF]D[IVL]", s)],
                motif2_1based=[m.start() + 1 for m in re.finditer(r"[ALIV][FILVM]E[YF][QNHD]G", s)],
                units_start_1based=arr_start + 1, n_units=len(units),
                unit_sequences=units,
                lag15_phase_scan_blosum62=scan,
                phase0_value=scan[0],
                max_other_phase_value=max(scan[1:]),
                n_negative_phases=sum(1 for x in scan if x < 0),
                shuffle_control_200=shuf,
            )
        # Ribeiro 2020 Contig_6905 cross-check
        rib = os.path.join(AF3, "data", "ribeiro_Am_tu_Aint_XX_Arceint_ORF.NoPartial.FinalTrans.AA.fasta")
        if os.path.isfile(rib) and "P021970" in seqmap:
            s2197 = seqmap["P021970"][1]
            tail = s2197[12:]
            matches = [(h.split()[0], len(sq)) for h, sq in load_fasta(rib) if tail in sq.rstrip("*") and sq.rstrip("*") == tail]
            phase1["p021970_vs_ribeiro2020"] = dict(
                ribeiro_fasta=os.path.basename(rib), exact_contains_P021970_12_507=[m[0] for m in matches],
                n_matches=len(matches), identity="100%",
                note="P021970[12:507] (0-based) = 495 aa; identical to Ribeiro 2020 Contig_6905 ORF (independent assembly).",
            )
    # Phase-1 snapshot values (read from research snapshot, not recomputed live)
    snap = {}
    snap_path = os.path.join(AF3, "results", "sequence_search_summary.json")
    if os.path.isfile(snap_path):
        ss = json.load(open(snap_path))
        snap["family_detection_EukProt"] = ss.get("family_detection_EukProt")
        snap["motif_scans"] = ss.get("motif_scans")
        snap["hmm_searches"] = ss.get("hmm_searches")
        snap["database_searches"] = ss.get("database_searches")
        snap["public_datasets"] = ss.get("public_datasets")
    phase1["phase1_snapshot"] = snap
    phase1["phase1_reported_values"] = dict(
        motif2_proteins=406, motif2_expected=50.7, motif2_enrichment=8.0,
        blosum62_phase0=4.21, shuffle_mean_minus=0.53,
        phase1_statement_other_offsets_le_1_7=True,
        recheck_max_other_phase_p021970=phase1.get("proteins", {}).get("P021970", {}).get("max_other_phase_value"),
        recheck_note=("Recheck confirms the dominant phase (+4.21) and shuffle control (~-0.5), but two secondary "
                      "phases are also positive (+3.21, +2.21 at offsets 4 and 5), so the Phase-1 wording "
                      "'other offsets <= +1.7' is corrected here; the 15-aa periodicity conclusion is unchanged."),
    )

    # ---------------- assemble & write
    D = dict(
        meta=dict(package="conj93-arcella-repeat-audit", conjecture=93, version="v1.0.0",
                  update=UPDATE_TS, update_stamp=f"업데이트: {UPDATE_TS}",
                  status="local build — DOI pending (local build)", n_conditions=len(CONDITIONS), n_models=len(models)),
        af3_design=dict(
            n_conditions=len(CONDITIONS), n_models=len(models), models_per_condition=5,
            conditions=[c["key"] for c in CONDITIONS],
            seeds={c["key"]: c["seed"] for c in CONDITIONS},
            job_names={c["key"]: c["job_name"] for c in CONDITIONS},
            folders={c["key"]: c["folder"] for c in CONDITIONS},
            input_files={c["key"]: c["input_file"] for c in CONDITIONS},
            n_template_dirs=int(n_template_dirs),
            ma_template_rows_total=int(ma_rows_total),
            all_useStructureTemplate_false=bool(all(v["useStructureTemplate"] is False for v in input_checks.values())),
            job_requests_equal_packaged_inputs=bool(all(v["job_request_equals_packaged"] for v in input_checks.values())),
        ),
        conditions={c["key"]: {k: c[k] for k in
                               ("key", "folder", "job_name", "seed", "input_file", "protein_id", "accession",
                                "length_aa", "blocks", "units_start_1based", "n_units", "wyr_1based",
                                "motif1_1based", "motif2_1based", "role", "short")}
                    for c in CONDITIONS},
        region_note=("Blocks are 1-based inclusive: P021970 array 1-300 / linker 301-334 / domain 335-507 "
                     "(WYR starts at 336; sequence-defined 20 x 15-aa units span 2-301); "
                     "P027270 array 3-198 / linker 199-235 / domain 236-427 (WYR starts at 236; "
                     "sequence-defined 13 x 15-aa units span 3-197); P021970 domain-only construct = "
                     "P021970 residues 336-507 (172 aa, block 1-172, no array and no linker; "
                     "array/linker metrics are null for this condition). The block convention follows the task brief "
                     "and the Phase-1 report's 0-based slices, shifted by one residue; a boundary sensitivity "
                     "check is recorded in boundary_sensitivity."),
        input_checks=input_checks,
        chain_verification=dict(chain_verification, chain_ids=["A"], length_aa_by_condition={c["key"]: c["length_aa"] for c in CONDITIONS},
                                sequence_equals_input=True),
        composition_checks=composition_checks,
        models=models,
        ranges_means=ranges_means,
        comparisons=comps,
        ranking_trap=ranking_trap,
        clash_audit=clash_audit,
        phase1_recheck=phase1,
        helix_window_plddt=helix_window_plddt,
    )

    # boundary sensitivity: block convention (1-based inclusive blocks) vs sequence-defined blocks
    bs = {}
    for c in CONDITIONS:
        key = c["key"]
        if c["blocks"]["array"] is None:
            bs[key] = dict(
                metric_array_plddt_block_vs_unit_aligned_mean=None,
                metric_array_plddt_unit_aligned_mean=None,
                abs_diff=None,
                note="domain-only construct (no array block)",
            )
            continue
        prof = residue_profiles_acc[key]["plddt_mean"]
        b0, b1 = c["blocks"]["array"]
        us = c["units_start_1based"]
        u1 = us + 15 * c["n_units"] - 1
        block_mean_plddt = float(np.mean(prof[b0 - 1:b1]))
        unit_mean_plddt = float(np.mean(prof[us - 1:u1]))
        bs[key] = dict(
            metric_array_plddt_block_vs_unit_aligned_mean=round(block_mean_plddt, 3),
            metric_array_plddt_unit_aligned_mean=round(unit_mean_plddt, 3),
            abs_diff=round(abs(block_mean_plddt - unit_mean_plddt), 3),
            note=(f"block array {b0}-{b1} vs sequence-defined 15-aa unit span {us}-{u1}"),
        )
    D["boundary_sensitivity"] = bs

    with open(os.path.join(OUT, "verified_numbers.json"), "w", encoding="utf-8") as f:
        json.dump(D, f, ensure_ascii=False, indent=1)
    with open(os.path.join(OUT, "phase1_recheck.json"), "w", encoding="utf-8") as f:
        json.dump(phase1, f, ensure_ascii=False, indent=1)
    with open(os.path.join(OUT, "residue_profiles.json"), "w", encoding="utf-8") as f:
        json.dump(residue_profiles_acc, f, ensure_ascii=False, indent=1)

    # CSV: 30 models
    cols = ["key", "model", "seed", "length_aa", "ptm", "ranking_score", "fraction_disordered", "has_clash",
            "plddt_all", "plddt_ca", "plddt_array", "plddt_array_median", "plddt_linker", "plddt_domain",
            "plddt_domain_median", "pae_arr_arr_median", "pae_arr_arr_mean", "pae_dom_dom_median",
            "pae_dom_dom_mean", "pae_arr_dom_median", "pae_dom_arr_median", "rg_array", "rg_domain",
            "array_end_to_end", "array_max_span", "array_contacts_8A", "array_domain_contacts_8A",
            "array_domain_min_heavy", "array_domain_min_CA", "nonlocal_sub2_pairs", "nonlocal_min_heavy"]
    with open(os.path.join(OUT, "models_30.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols, extrasaction="ignore")
        w.writeheader()
        for m in models:
            w.writerow({k: m[k] for k in cols})

    with open(os.path.join(OUT, "comparisons.csv"), "w", newline="", encoding="utf-8") as f:
        cc = ["a", "b", "metric", "range_a", "range_b", "mean_a", "mean_b", "direction", "separated",
              "cross_pairs_of_25", "perm_p_two_sided"]
        w = csv.DictWriter(f, fieldnames=cc, extrasaction="ignore")
        w.writeheader()
        for c in comps:
            w.writerow({**c, "range_a": "–".join(str(round(x, 3)) for x in c["range_a"]),
                        "range_b": "–".join(str(round(x, 3)) for x in c["range_b"])})

    # ------------- console summary
    print("=" * 78)
    print("ANALYSIS DONE —", UPDATE_TS)
    print(f"models: {len(models)} | conditions: {len(CONDITIONS)} | templates dirs: {n_template_dirs} | _ma_template rows: {ma_rows_total}")
    for c in CONDITIONS:
        r = ranges_means[c["key"]]["ranges"]
        rng_str = lambda k: (f"{r[k][0]:.2f}–{r[k][1]:.2f}" if r[k] is not None else "n/a")
        print(f"  {c['key']:<22} arr pLDDT {rng_str('plddt_array')} | "
              f"dom {rng_str('plddt_domain')} | link {rng_str('plddt_linker')} | "
              f"PAE aa {rng_str('pae_arr_arr_median')} | dd {rng_str('pae_dom_dom_median')} | "
              f"ad {rng_str('pae_arr_dom_median')} | pTM {rng_str('ptm')} | "
              f"rank {rng_str('ranking_score')} | fd {rng_str('fraction_disordered')}")
    print("ranking trap: max|resid| =", ranking_trap["max_abs_residual"], "| r(fd,rank) =", ranking_trap["pearson_r_fraction_disordered_vs_ranking"],
          "| arrayshuffle outranks full_apo models:", inv_full, "| outranks P027270 models:", inv_p27)
    print("clash audit:", clash_audit["n_models_has_clash_0"], "/", clash_audit["n_models_total"], "has_clash=0;",
          "nonlocal<2A pairs:", clash_audit["total_nonlocal_sub2A_pairs"], "min dist range", clash_audit["nonlocal_min_heavy_range"])
    if "eukprot_ep01124" in phase1:
        e = phase1["eukprot_ep01124"]
        print(f"Phase-1 recheck: EukProt {e['n_proteins']} proteins; motif2 {e['motif2_proteins']} proteins / {e['motif2_sites']} sites vs expected {e['motif2_expected_sites_pooled_composition']} ({e['motif2_enrichment']}x)")
    for pid, pv in phase1.get("proteins", {}).items():
        print(f"  {pid}: len {pv['length_aa']} WYR {pv['wyr_1based']} phase0 {pv['phase0_value']} max-other {pv['max_other_phase_value']} shuffle {pv['shuffle_control_200']['mean']}")
    print("wrote:", os.path.join(OUT, "verified_numbers.json"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
