#!/usr/bin/env python3
# 업데이트: 2026-12-28 22:00 KST
"""07_verify_package.py — verify the #93 local preprint package.

Checks (no network, read-only except optional --out report / --write-manifest):
  * figures exist (PNG 300 dpi + PDF); 6 input JSONs
  * results/verified_numbers.json internal consistency (6 conditions x 5 = 30 models, template-free,
    chain verified 30/30, has_clash 0 & 0 non-bonded <2.0 A pairs, ranking_trap inversions m0-m2,
    Phase-1 recheck motif2 406 / 408 vs 50.52 = 8.08x; domain-only arm values)
  * MANUSCRIPT_KO.pdf: pages, bytes, SHA-256, per-page update stamp, margin check,
    glyph coverage per embedded font (0 missing), forbidden string / secret scan
  * text files: update stamp, forbidden degree/exaggeration strings (0 hits), secret patterns (0 hits)
  * results/sha256_manifest.txt: covers every package file except .git/ and the manifest itself;
    every hash matches
  * git (if repo present): one commit, clean working tree, tracked file count

Usage:
  python3 scripts/07_verify_package.py [--out /path/outside/repo.json] [--write-manifest]
Exit code 0 if all checks pass, 1 otherwise.
"""
import argparse
import hashlib
import json
import os
import re
import subprocess
import sys

from fontTools.ttLib import TTFont

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.dirname(HERE)
ROOT = os.path.dirname(os.path.dirname(PKG))
FONT_DIR = os.path.join(ROOT, "reports", "assets", "fonts")
UPDATE_TS = os.environ.get("CONJ93_UPDATE_TS") or "2026-12-28 22:00 KST"
STAMP = f"업데이트: {UPDATE_TS}"

# built from code points so that the literal strings never occur in this package
FORBIDDEN = ["Pharm\u002eD\u002e", "\uc138\uacc4 \ucd5c\ucd08", "\ucd5c\ucd08", "world\u0027s first", "world\u2019s first", "\ubaa8\uc21c", "contra" "diction", "Contra" "diction"]

REQUIRED = [
    "MANUSCRIPT.md", "MANUSCRIPT_KO.pdf", "README.md", "CITATION.cff", "LICENSE", "LICENSE-DATA",
    "NOTICE.md", "terms_of_use.md", ".gitignore", "requirements.txt",
    "results/verified_numbers.json", "results/models_30.csv", "results/comparisons.csv",
    "results/phase1_recheck.json", "results/residue_profiles.json", "results/sha256_manifest.txt",
    "data/phase3/phase3_extra_homologs_repeats.fasta", "data/phase3/phase3_extra_homologs_metadata.tsv",
    "docs/phase1-audit-2026-12-28.md",
    "inputs/README_inputs.md", "inputs/CONJ93_representatives.fasta",
    "inputs/af3_93_p021970_full_apo.json", "inputs/af3_93_p021970_helixswap.json",
    "inputs/af3_93_p021970_arrayshuffle.json", "inputs/af3_93_p027270_full_apo.json",
    "inputs/af3_93_p027270_helixswap.json", "inputs/af3_93_p021970_domain_only.json",
    "scripts/01_analyze_af3_30models.py", "scripts/02_make_fig1_periodicity_architecture.py",
    "scripts/03_make_fig2_ladder.py", "scripts/04_make_fig3_ranking_trap.py",
    "scripts/04b_make_fig4_domain_only.py",
    "scripts/05_write_manuscript_md.py", "scripts/06_build_ko_pdf.py",
    "scripts/07_verify_package.py", "scripts/README.md",
    "figures/fig1_periodicity_and_architecture.png", "figures/fig1_periodicity_and_architecture.pdf",
    "figures/fig2_3arm_plddt_and_pae_ladder.png", "figures/fig2_3arm_plddt_and_pae_ladder.pdf",
    "figures/fig3_ranking_score_disorder_trap.png", "figures/fig3_ranking_score_disorder_trap.pdf",
    "figures/fig4_domain_only_stabilization.png", "figures/fig4_domain_only_stabilization.pdf",
]

TEXT_FILES = [
    "MANUSCRIPT.md", "README.md", "NOTICE.md", "CITATION.cff", "LICENSE", "LICENSE-DATA",
    "terms_of_use.md", "inputs/README_inputs.md", "scripts/README.md", "scripts/07_verify_package.py",
    "scripts/01_analyze_af3_30models.py", "scripts/02_make_fig1_periodicity_architecture.py",
    "scripts/03_make_fig2_ladder.py", "scripts/04_make_fig3_ranking_trap.py",
    "scripts/04b_make_fig4_domain_only.py",
    "scripts/05_write_manuscript_md.py", "scripts/06_build_ko_pdf.py", "requirements.txt", ".gitignore",
    "docs/phase1-audit-2026-12-28.md",
]

SECRET_PATTERNS = {
    "github_token": r"\b(?:ghp|gho|ghu|ghs|ghr)_[A-Za-z0-9]{30,}\b|\bgithub_pat_[A-Za-z0-9_]{30,}\b",
    "openai_sk": r"\bsk-[A-Za-z0-9]{20,}\b",
    "slack_token": r"\bxox[baprs]-[A-Za-z0-9-]{10,}\b",
    "aws_key": r"\bAKIA[0-9A-Z]{16}\b",
    "zenodo_token": r"(?i)zenodo[_-]?token\s*[:=]\s*[A-Za-z0-9]{10,}",
    "phone_kr": r"(?:\+82[ -]?10[ -]?\d{3,4}[ -]?\d{4})|\b010[ -]?\d{4}[ -]?\d{4}\b",
    "email": r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}",
}


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def package_files():
    """All regular files under PKG excluding .git/ and the manifest itself."""
    out = []
    for dp, dns, fns in os.walk(PKG):
        dns[:] = sorted(d for d in dns if d not in (".git", "__pycache__"))
        for fn in sorted(fns):
            if fn.endswith(".pyc"):
                continue
            rel = os.path.relpath(os.path.join(dp, fn), PKG).replace(os.sep, "/")
            if rel == "results/sha256_manifest.txt":
                continue
            out.append(rel)
    return sorted(out)


def write_manifest():
    lines = []
    for rel in package_files():
        lines.append(f"{sha256(os.path.join(PKG, rel))}  {rel}")
    p = os.path.join(PKG, "results", "sha256_manifest.txt")
    with open(p, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    return len(lines)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=None, help="optional path (outside the repo) to write the JSON report")
    ap.add_argument("--write-manifest", action="store_true", help="(re)write results/sha256_manifest.txt before checking")
    args = ap.parse_args()

    if args.write_manifest:
        n = write_manifest()
        print(f"wrote results/sha256_manifest.txt ({n} files)")

    report = {"package": PKG, "update": UPDATE_TS, "checks": {}, "ok": True}

    # ---------- required files
    missing = [p for p in REQUIRED if not os.path.isfile(os.path.join(PKG, p))]
    report["checks"]["required_files"] = {"n_required": len(REQUIRED), "missing": missing, "ok": not missing}
    if missing:
        report["ok"] = False

    # ---------- figures
    figs = {}
    try:
        from PIL import Image
        for name in ["fig1_periodicity_and_architecture", "fig2_3arm_plddt_and_pae_ladder", "fig3_ranking_score_disorder_trap", "fig4_domain_only_stabilization"]:
            p = os.path.join(PKG, "figures", name + ".png")
            im = Image.open(p)
            dpi = im.info.get("dpi", (0, 0))
            figs[name] = {"pixels": im.size, "dpi": [round(float(dpi[0]), 2), round(float(dpi[1]), 2)],
                          "bytes": os.path.getsize(p), "png_ok": im.format == "PNG" and round(float(dpi[0])) == 300,
                          "pdf_bytes": os.path.getsize(os.path.join(PKG, "figures", name + ".pdf"))}
        figs_ok = all(v["png_ok"] and v["pdf_bytes"] > 20000 for v in figs.values())
    except Exception as e:  # noqa
        figs_ok = False
        figs["error"] = repr(e)
    report["checks"]["figures"] = {"figures": figs, "ok": figs_ok}
    if not figs_ok:
        report["ok"] = False

    # ---------- phase3 data (2 files; hashes match the research/conjecture-93 source)
    p3 = {}
    p3_ok = True
    try:
        fa = os.path.join(PKG, "data", "phase3", "phase3_extra_homologs_repeats.fasta")
        ts = os.path.join(PKG, "data", "phase3", "phase3_extra_homologs_metadata.tsv")
        fasta_ids = [l for l in open(fa, encoding="utf-8") if l.startswith(">")]
        rows = sum(1 for _ in open(ts, encoding="utf-8")) - 1
        p3 = {"fasta_sha256": sha256(fa), "fasta_records": len(fasta_ids),
              "tsv_sha256": sha256(ts), "tsv_rows": rows}
        p3_ok = (p3["fasta_sha256"] == "c19c0a90601d65f1ae0c7130edd6e874d276c642bfc751371f263d9c082634ed"
                 and p3["tsv_sha256"] == "098f1346f3b6900f52c772343f864ce881a41e95308c1650fb7de2946d2882f3"
                 and len(fasta_ids) == 124 and rows == 175)
    except Exception as e:  # noqa
        p3 = {"error": repr(e)}
        p3_ok = False
    report["checks"]["phase3_data"] = {**p3, "ok": bool(p3_ok)}
    if not p3_ok:
        report["ok"] = False

    # ---------- verified_numbers.json
    D = json.load(open(os.path.join(PKG, "results", "verified_numbers.json")))
    n_models = len(D["models"])
    conds = sorted(set(m["key"] for m in D["models"]))
    ma_rows = D["af3_design"]["ma_template_rows_total"]
    n_tdirs = D["af3_design"]["n_template_dirs"]
    all_tf = D["af3_design"]["all_useStructureTemplate_false"]
    clash = D["clash_audit"]
    trap = D["ranking_trap"]
    euk = D["phase1_recheck"]["eukprot_ep01124"]
    inputs_ok = all(v.get("job_request_equals_packaged") and v.get("useStructureTemplate") is False
                    and v.get("protein_equals_input") and v.get("template_dir_present") is False
                    for v in D["input_checks"].values())
    do_rm = D["ranges_means"]["p021970_domain_only"]["ranges"]
    do_ok = (do_rm["plddt_domain"][0] >= 81.0 and do_rm["plddt_domain"][1] <= 82.2
             and do_rm["ptm"][0] >= 0.69 and do_rm["ptm"][1] <= 0.74
             and do_rm["pae_dom_dom_median"][0] >= 7.4 and do_rm["pae_dom_dom_median"][1] <= 8.5)
    hsw_ok = (trap["arrayshuffle_models_outranking_all_p027270_helixswap"] == [0]
              and trap["max_ranking_p027270_helixswap"] == 0.62
              and D["ranges_means"]["p027270_helixswap"]["ranges"]["pae_arr_arr_median"] == [21.3, 21.5])
    json_ok = (n_models == 30 and len(conds) == 6 and ma_rows == 0 and n_tdirs == 0 and all_tf
               and D["chain_verification"].get("n_models_verified") == 30
               and D["chain_verification"].get("all_verified") is True
               and all(m["has_clash"] == 0.0 for m in D["models"])
               and clash["n_models_has_clash_0"] == 30
               and clash["n_models_with_nonlocal_sub2A_pairs"] == 0
               and clash["total_nonlocal_sub2A_pairs"] == 0
               and trap["max_abs_residual"] <= 0.011
               and trap["arrayshuffle_models_outranking_all_p021970_full_apo"] == [0, 1, 2]
               and trap["arrayshuffle_models_outranking_all_p027270_full_apo"] == [0, 1, 2]
               and hsw_ok and do_ok
               and trap["max_ranking_full_apo"] == 0.56 and trap["max_ranking_p027270"] == 0.61
               and euk["motif2_proteins"] == 406 and euk["motif2_sites"] == 408
               and abs(euk["motif2_enrichment"] - 8.08) < 0.02
               and len(D["input_checks"]) == 6 and inputs_ok
               and len(D["comparisons"]) == 70)
    report["checks"]["verified_numbers"] = {
        "n_models": n_models, "conditions": conds, "n_conditions": len(conds),
        "ma_template_rows_total": ma_rows, "n_template_dirs": n_tdirs, "all_useStructureTemplate_false": all_tf,
        "chain_verified": D["chain_verification"].get("n_models_verified"),
        "has_clash_zero_models": clash["n_models_has_clash_0"],
        "nonlocal_sub2A_pairs": clash["total_nonlocal_sub2A_pairs"],
        "ranking_trap_max_abs_residual": trap["max_abs_residual"],
        "ranking_trap_inversions_full_apo": trap["arrayshuffle_models_outranking_all_p021970_full_apo"],
        "ranking_trap_inversions_p027270": trap["arrayshuffle_models_outranking_all_p027270_full_apo"],
        "phase1_motif2": [euk["motif2_proteins"], euk["motif2_sites"], euk["motif2_enrichment"]],
        "domain_only_ranges": {"plddt_domain": do_rm["plddt_domain"], "ptm": do_rm["ptm"],
                              "pae_dom_dom_median": do_rm["pae_dom_dom_median"]},
        "n_comparisons": len(D["comparisons"]), "ok": bool(json_ok),
    }
    if not json_ok:
        report["ok"] = False

    # ---------- PDF
    import pymupdf
    pdf_path = os.path.join(PKG, "MANUSCRIPT_KO.pdf")
    doc = pymupdf.open(pdf_path)
    pages = doc.page_count
    W, H = doc[0].rect.width, doc[0].rect.height
    full_text = []
    stamp_pages = 0
    margin_bad = []
    glyph_missing = {}
    fonts_needed = {}
    for f in os.listdir(FONT_DIR):
        if f.startswith("Noto") and f.endswith(".ttf") and "KR" in f:
            cm = set(TTFont(os.path.join(FONT_DIR, f)).getBestCmap().keys())
            fonts_needed[f[:-4]] = cm
    for i, page in enumerate(doc):
        t = page.get_text()
        full_text.append(t)
        if STAMP in t:
            stamp_pages += 1
        for b in page.get_text("blocks"):
            x0, y0, x1, y1 = b[:4]
            if x0 < 38 or x1 > W - 38 or y0 < 28 or y1 > H - 24:
                margin_bad.append({"page": i + 1, "bbox": [round(x0, 1), round(y0, 1), round(x1, 1), round(y1, 1)],
                                   "text": b[4][:40]})
        d = page.get_text("dict")
        for blk in d["blocks"]:
            for line in blk.get("lines", []):
                for span in line.get("spans", []):
                    fname = span["font"].split("+")[-1]
                    cm = fonts_needed.get(fname)
                    for ch in span["text"]:
                        if ch in "\n\r\t \u00a0":
                            continue
                        if ord(ch) == 0 or ch == "\ufffd" or (cm is not None and ord(ch) not in cm):
                            key = f"{fname}: U+{ord(ch):04X}"
                            glyph_missing[key] = glyph_missing.get(key, 0) + 1
    pdf_text = "\n".join(full_text)
    forbidden_hits = {s: pdf_text.count(s) for s in FORBIDDEN}
    pdf_ok = (stamp_pages == pages and not margin_bad and not glyph_missing
              and all(v == 0 for v in forbidden_hits.values()) and "\x00" not in pdf_text)
    report["checks"]["pdf"] = {
        "path": os.path.relpath(pdf_path, PKG), "pages": pages, "bytes": os.path.getsize(pdf_path),
        "sha256": sha256(pdf_path), "update_stamp_pages": f"{stamp_pages}/{pages}",
        "stamp_string": STAMP,
        "margin_out_of_bounds_blocks": len(margin_bad), "margin_examples": margin_bad[:5],
        "glyph_missing": glyph_missing, "forbidden_hits": forbidden_hits, "nul_chars": pdf_text.count("\x00"),
        "first_page_title_snippet": full_text[0][:180].replace("\n", " "), "ok": bool(pdf_ok),
    }
    if not pdf_ok:
        report["ok"] = False

    # ---------- text files: stamp, forbidden, secrets
    text_report = {}
    all_text_for_secret = [pdf_text]
    for rel in TEXT_FILES:
        p = os.path.join(PKG, rel)
        if not os.path.isfile(p):
            continue
        t = open(p, errors="replace").read()
        if rel != "scripts/07_verify_package.py":
            all_text_for_secret.append(t)
        fh = {s: t.count(s) for s in FORBIDDEN}
        must_stamp = rel in ("README.md", "MANUSCRIPT.md", "CITATION.cff", "NOTICE.md")
        text_report[rel] = {"forbidden": fh, "has_stamp": STAMP in t, "stamp_required": must_stamp,
                            "forbidden_ok": all(v == 0 for v in fh.values()),
                            "stamp_ok": (STAMP in t) if must_stamp else True}
    text_ok = all(v["forbidden_ok"] and v["stamp_ok"] for v in text_report.values())
    report["checks"]["text_files"] = {"files": text_report, "ok": bool(text_ok)}
    if not text_ok:
        report["ok"] = False

    KEY_STRINGS = ["0.000971", "0.10278", "0.17966", "+0.1613", "14.143", "0.975", "0.883", "1.313", "7.94", "6.34",
                   "P023380", "effective n = 1 per condition", "exploratory descriptive separation",
                   "0.8\u00b7ipTM + 0.2\u00b7pTM", "신규 33개 유전자에서 내부 반복단위의 인접 유사성 증가는 통계적으로 재현되지 않았다"]
    md_text = open(os.path.join(PKG, "MANUSCRIPT.md"), encoding="utf-8").read()
    md_keys_missing = [k for k in KEY_STRINGS if k not in md_text]
    report["checks"]["manuscript_v110_content"] = {"required": len(KEY_STRINGS), "missing": md_keys_missing, "ok": not md_keys_missing}
    if md_keys_missing:
        report["ok"] = False

    pdf_norm = " ".join(pdf_text.split())
    PDF_KEYS = ["0.000971", "0.10278", "0.17966", "+0.1613", "14.143", "0.975", "0.883", "1.313", "7.94", "6.34", "P023380",
                "0.8\u00b7ipTM + 0.2\u00b7pTM", "\ud0d0\uc0c9\uc801 \uae30\uc220 \ubd84\ub9ac", "\uc2e4\uc9c8 n = 1/\uc870\uac74"]
    pdf_keys_missing = [k for k in PDF_KEYS if k not in pdf_norm]
    report["checks"]["pdf_v110_content"] = {"required": len(PDF_KEYS), "missing": pdf_keys_missing, "ok": not pdf_keys_missing}
    if pdf_keys_missing:
        report["ok"] = False

    secret_hits = {}
    blob = "\n".join(all_text_for_secret)
    for name, pat in SECRET_PATTERNS.items():
        hits = re.findall(pat, blob)
        if hits:
            secret_hits[name] = len(hits)
    report["checks"]["secrets_scan"] = {"patterns": list(SECRET_PATTERNS), "hits": secret_hits, "ok": not secret_hits}
    if secret_hits:
        report["ok"] = False

    # ---------- sha256 manifest
    man_path = os.path.join(PKG, "results", "sha256_manifest.txt")
    man_ok = os.path.isfile(man_path)
    man_info = {"n_listed": 0, "n_files": 0, "missing_from_manifest": [], "hash_mismatch": [], "extra_in_manifest": []}
    if man_ok:
        listed = {}
        for line in open(man_path, encoding="utf-8"):
            line = line.rstrip("\n")
            if not line:
                continue
            h, rel = line.split("  ", 1)
            listed[rel] = h
        actual = package_files()
        man_info["n_listed"] = len(listed)
        man_info["n_files"] = len(actual)
        man_info["missing_from_manifest"] = [r for r in actual if r not in listed]
        man_info["extra_in_manifest"] = [r for r in listed if r not in actual]
        mism = []
        for rel in actual:
            if rel in listed and sha256(os.path.join(PKG, rel)) != listed[rel]:
                mism.append(rel)
        man_info["hash_mismatch"] = mism
        man_ok = (not man_info["missing_from_manifest"] and not man_info["extra_in_manifest"] and not mism)
    report["checks"]["sha256_manifest"] = {**man_info, "ok": bool(man_ok)}
    if not man_ok:
        report["ok"] = False

    # ---------- git
    git_dir = os.path.join(PKG, ".git")
    git_report = {}
    if os.path.isdir(git_dir):
        def g(*a):
            return subprocess.run(["git", "-C", PKG, *a], capture_output=True, text=True).stdout.strip()
        commits = g("rev-list", "--count", "HEAD")
        sha = g("rev-parse", "HEAD")
        status = g("status", "--porcelain")
        tracked = g("ls-files").splitlines()
        git_report = {"repo": True, "n_commits": int(commits) if commits.isdigit() else commits, "HEAD": sha,
                      "status_clean": status == "", "tracked_files": len(tracked),
                      "branch": g("rev-parse", "--abbrev-ref", "HEAD")}
        git_ok = git_report["status_clean"] and git_report["n_commits"] >= 1
    else:
        git_report = {"repo": False, "note": "no .git yet (commit after verification)"}
        git_ok = True
    report["checks"]["git"] = {**git_report, "ok": bool(git_ok)}
    if not git_ok:
        report["ok"] = False

    # ---------- print summary
    print("=" * 78)
    print("PACKAGE VERIFICATION —", PKG)
    print("=" * 78)
    print(f"overall: {'PASS' if report['ok'] else 'FAIL'}")
    for k, v in report["checks"].items():
        print(f"  [{'ok' if v.get('ok') else 'FAIL'}] {k}")
    p = report["checks"]["pdf"]
    print(f"\nPDF: pages={p['pages']} bytes={p['bytes']} sha256={p['sha256']}")
    print(f"     stamp {p['update_stamp_pages']} | margin violations {p['margin_out_of_bounds_blocks']} | glyph missing {len(p['glyph_missing'])} | forbidden {p['forbidden_hits']}")
    if p["glyph_missing"]:
        print("     glyph_missing:", p["glyph_missing"])
    if p["margin_examples"]:
        print("     margin examples:", p["margin_examples"])
    j = report["checks"]["verified_numbers"]
    print(f"JSON: models={j['n_models']} conditions={j['n_conditions']} ma_template={j['ma_template_rows_total']} "
          f"template_dirs={j['n_template_dirs']} chain_verified={j['chain_verified']}/30 "
          f"has_clash0={j['has_clash_zero_models']}/30 nonlocal_sub2={j['nonlocal_sub2A_pairs']} "
          f"trap_resid={j['ranking_trap_max_abs_residual']} inversions={j['ranking_trap_inversions_full_apo']}/{j['ranking_trap_inversions_p027270']}")
    print("TEXT forbidden:", {k: v["forbidden"] for k, v in text_report.items() if any(v["forbidden"].values())} or "0 in all scanned text files")
    print("SECRETS:", secret_hits or "0 hits")
    print("MANIFEST:", {k: v for k, v in man_info.items()})
    print("GIT:", git_report)

    if args.out:
        with open(args.out, "w") as f:
            json.dump(report, f, ensure_ascii=False, indent=1)
        print("wrote", args.out)
    return 0 if report["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
