# Independent computational audit of Claude Conjecture #93 — *Arcella intermedia* 15-aa helical-repeat protein P021970: a six-condition, 30-model AlphaFold 3 template-free test (P021970 full-apo / helix-swap / array-shuffle ladder + independent homolog P027270 full-apo and helix-swap)

**업데이트: 2026-12-28 22:00 KST** · **Version 1.1.0 — local major revision (not pushed; v1.0.0 Release and existing DOI 10.5281/zenodo.25709392 unchanged; no v1.1.0 Release or Zenodo record)** · **Published record: v1.0.0 (Release v1.0.0 · Zenodo record 25709392)** · **Resource type: Preprint (computational; not peer reviewed; no wet-lab data)**  
**Author:** Gilboda (@gilboda1), Ph.D. · ORCID [0009-0007-7658-6561](https://orcid.org/0009-0007-7658-6561)  
**DOI:** [10.5281/zenodo.25709392](https://doi.org/10.5281/zenodo.25709392) (v1.0.0 Version DOI; Concept DOI [10.5281/zenodo.25709391](https://doi.org/10.5281/zenodo.25709391); Zenodo record <https://zenodo.org/records/25709392>) — unchanged in the local v1.1.0 revision (not pushed, not deposited); companion methodology preprint [10.5281/zenodo.25705162](https://doi.org/10.5281/zenodo.25705162)  
**Status:** published record v1.0.0 — GitHub [jacobach5025-blip/conj93-arcella-repeat-audit](https://github.com/jacobach5025-blip/conj93-arcella-repeat-audit), Release `v1.0.0` (id 500508616); Zenodo record [25709392](https://zenodo.org/records/25709392) (v1.0.0). **v1.1.0 local major revision — not pushed; no GitHub Release/tag and no Zenodo record for v1.1.0**; the Phase-3 sequence-axis rounds 1–4 and the Major Revision terminology/statistics corrections are described in the version history and §4  
**Licence:** text, tables, figures CC BY 4.0 (`LICENSE`, `LICENSE-DATA`) · AlphaFold Server output under the AlphaFold Server Output Terms of Use (`terms_of_use.md`)  
**Companion files:** `README.md` · `MANUSCRIPT_KO.pdf` (Korean typeset version) · `results/verified_numbers.json` · `results/models_30.csv` · `results/comparisons.csv` · `results/phase1_recheck.json` · `data/phase3/` (`phase3_extra_homologs_repeats.fasta`, `phase3_extra_homologs_metadata.tsv`) · `figures/` · `inputs/` · `scripts/` · `docs/phase1-audit-2026-12-28.md`

> **AlphaFold Server Output Terms of Use** apply to all AF3-derived numbers and figures (<https://alphafoldserver.com/output-terms>). No AF3 output coordinates (mmCIF), full-data JSON, PAE matrices or MSAs are redistributed.

---

## Abstract

**Statistical scope (stated first).** Each AF3 condition was run with a single seed (93001–93005, 93007); its 5 models are five diffusion samples from that one seed — **effective n = 1 per condition** — so condition effects and seed effects are not separable. Every "5/5", "25/25" or "15/15" statement below is an **exploratory descriptive separation** of model-level ranges, not independent replication. All AF3 values are prediction-confidence metrics; AF3 does not measure binding or affinity. `useStructureTemplate: false` blocks structural templates at inference only — MSA and learned model memory are retained.

**Background.** Claude Conjecture #93 (Version 1, released 2026-12-17T16:19:47Z, <https://conjectures.claude.com/genome-gazing/93>; `content_sha256 15046e6a…ee7f`; status conjecture/Open) asks whether *"helical-repeat proteins of some testate amoebae may mark sites where editing adds adenosines to mitochondrial RNA"*; the card states that *"a minority of these proteins are predicted to target the sequence 16–18 nucleotides upstream of sites where mitochondrial RNA gains an extra adenosine."* The Phase-1 audit (packaged as `docs/phase1-audit-2026-12-28.md`) recovered the protein family in EukProt v3 `EP01124` (*Arcella intermedia*, 37,366 ORFs, Trinity assembly of SRR5396453): the nuclease-like motif2 `[ALIV][FILVM]E[YF][QNHD]G` occurs in **406 proteins** versus 50.7 expected from amino-acid composition (8.0×), and 119 proteins (69 Trinity genes, 34 complete ORFs) show a 15-aa periodicity run ≥5. The representative **P021970** (507-aa complete ORF: 20 × 15-aa helix array, 34-aa linker, 172-aa `WYR` nuclease-like domain) has a lag-15 BLOSUM62 mean of **+4.21** at its unit phase versus **−0.53** for shuffled controls, is identical (100%) to the independent Ribeiro 2020 assembly ORF `Am_tu_Aint_Contig_6905` (495 aa = P021970[12:507]), and has no structural template (UniProt 0, AlphaFold DB 0, RCSB sequence search 0 hits, Pfam PF08373/PF24308 0 hits). A second complete homolog, **P027270** (427 aa; 13 × 15-aa array; `WYR` at residue 236; motif1 at 323, motif2 at 334), was used for two independent replication arms (**P027270 full apo** and **P027270 helix-swap**, 13 helix units reordered, same multiset and composition), and the 172-aa WYR domain was modelled alone (**P021970 domain-only**, residues 336–507) as an independent-folding control. No prior independent audit of #93 was found on 2026-12-28 in the searched public indexes (0 teams; scoped index statement, not a priority claim). The 16–18 nt target sequence, the 408 confirmed editing sites and the 62.7-kb mitogenome are not public; we did not reconstruct or fabricate them.

**Methods.** Six AlphaFold Server (AF3) [1] single-chain jobs × 5 models = **30 models**, all `useStructureTemplate: false` (inference-time template blocking only; MSA and learned model memory retained): **P021970 full apo** (seed **93001**), **P021970 helix-swap** (the 20 helix units reordered, same unit multiset and composition; seed **93002**), **P021970 array-shuffle** (the 300-aa array residue-shuffled, same composition; seed **93003**), **P027270 full apo** (independent homolog; seed **93004**), and **P027270 helix-swap** (the 13 helix units reordered, same unit multiset and composition; seed **93005**). No `templates/` directory exists in any of the 6 output folders; **0 `_ma_template` rows in 30/30 mmCIF files**; chain A was asserted per model from the mmCIF sequence (**507 aa** for P021970 conditions, **427 aa** for P027270 conditions). Every number was recomputed by `scripts/01_analyze_af3_30models.py` from the output mmCIF coordinates, full-data PAE matrices and summary confidences; the Phase-1 sequence statistics were independently re-scanned from the EukProt v3 FASTA.

**Results.** (1) **Phase-1 recheck:** EukProt `EP01124` gives 406 motif2 proteins / 408 sites vs 50.52 expected (pooled composition; **8.08×**); P021970 lag-15 phase 0 = **+4.21** (200-shuffle mean −0.51, SD 0.12), P027270 phase 0 = **+5.50** (shuffle −0.48); P021970[12:507] is identical to Ribeiro 2020 `Contig_6905` (100%). (2) **P021970 three-arm ladder.** Array pLDDT: **73.78–75.66** (full apo) → **75.30–75.81** (helix-swap; not separated from full apo) → **46.49–47.86** (array-shuffle; −27.7 on means; exploratory descriptive separation 5/5). Domain pLDDT: **85.88–87.31** → **87.00–87.51** → **79.92–81.44**; linker: 76.05–76.88 → 74.78–75.16 → 67.42–69.67. PAE array–array median: **21.90–22.40 Å** → **27.30–27.90 Å** (+5.4 Å; exploratory descriptive separation 5/5) → **29.30–30.30 Å** (+7.7 Å). PAE domain–domain: 3.00–3.30 → 3.00–3.10 → 3.50–3.80 Å; PAE array–domain stays 30.80–31.30 / 31.40–31.50 / 30.90–31.30 Å; pTM 0.41–0.43 / 0.41–0.42 / 0.40–0.41. Array radius of gyration 53.3–59.4 → 47.4–59.8 → 35.0–42.0 Å (max Cα span 181–205 → 159–197 → 119–145 Å). (3) **Independent homolog P027270 full apo:** array pLDDT **82.63–83.68** (median 86.34–87.11), linker 79.99–80.42, domain 81.71–82.18 (median 88.42–88.63); PAE array–array **12.70 Å in all 5 sampled models** (−9.5 Å versus P021970 full apo), domain–domain 4.00 Å, array–domain 29.40–29.50 Å, pTM 0.49–0.50; array Rg 39.8–40.9 Å. (4) **P027270 helix-swap (independent homolog order control):** array pLDDT **79.51–80.09** (median 81.00–81.62; −3.5 vs P027270 full apo; exploratory descriptive separation 5/5), linker 78.63–79.42, domain 82.61–83.28 (median 89.00–89.53); **PAE array–array median 21.30–21.50 Å (+8.6–8.8 Å vs P027270 full apo 12.70 Å; exploratory descriptive separation 5/5)**, domain–domain 3.40–3.50 Å, array–domain 30.80–31.10 Å, pTM 0.50. The helix-swap PAE separation is therefore reproduced in **2/2 independent homologs** (P021970 +5.4 Å; P027270 +8.6–8.8 Å). (5) **P021970 domain-only (172 aa, residues 336–507; independent folding control):** the isolated WYR domain folds confidently on its own — pTM **0.70–0.73**, ranking 0.71–0.74, fraction_disordered 0.01–0.05, domain pLDDT **81.19–82.08** (median 86.16–87.07), PAE domain–domain 7.50–8.40 Å — but it is **−5.2 pLDDT lower and its domain–domain PAE is +4.5–5.4 Å looser than the same domain inside the full-length P021970 arm** (85.88–87.31; 3.00–3.30 Å; both exploratory descriptive separation 5/5), and its pLDDT is statistically indistinguishable from the domain inside the array-shuffle arm (79.92–81.44; not separated). The repeat array/linker is therefore associated with **higher WYR-domain prediction confidence (~+5 pLDDT, ~5 Å tighter domain–domain PAE; prediction confidence only)**. (6) **The `ranking_score` disorder-term discordance (official formula, not an algorithm defect).** The official single-chain formula is `ranking_score = 0.8·ipTM + 0.2·pTM + 0.5·fraction_disordered − 100·has_clash`; for single-chain jobs `ipTM` is NaN, so `ranking_score = pTM + 0.5 × fraction_disordered − 100 × has_clash` (Google DeepMind `alphafold3` `confidences.py`); across our 30 models the summary values satisfy this with max |residual| 0.01 (2-decimal rounding). The three low-confidence array-shuffle models **m0–m2** (fraction_disordered 0.43–0.46; array pLDDT 46.5–47.3) receive **ranking_score 0.62–0.63** — above all five P021970 full-apo models (0.54–0.56) and all five properly folded P027270 full-apo models (0.57–0.61; array pLDDT 82.6–83.7); m0 (0.63) also exceeds every P027270 helix-swap model (0.57–0.62) — an inversion expected from the 0.5 × fraction_disordered term of the official formula, not an algorithm defect. Condition-mean ranking among the 25 array-bearing models: array-shuffle **0.576** > P021970 full apo **0.552**, while mean array pLDDT is **47.1 vs 74.7**; the well-folded domain-only arm (mean ranking 0.724, pTM 0.70–0.73, pLDDT 81.2–82.1) sits above all of these and is not part of the inversion. (7) **Clash audit:** `has_clash = 0.0` in 30/30 models — under the official AF3 global criterion (a chain exceeds 50% of its residues or 100 atoms involved in clashes) — and a direct local scan finds no non-bonded heavy-atom pair <2.0 Å (minimum 2.08–2.53 Å), so the flag is consistent with the coordinates here. (8) **Phase-3 independent sequence-axis rounds (new §4):** rounds 1–4 (2026-12-28) did not replicate a family-wide adjacent-repeat similarity increase — Primary 33 (N ≥ 10) D (Lag-1 − Lag-2) = +0.1613, 21/33 positive, p = 0.10278; DOM 14 D = +0.1764, 9/14 positive, p = 0.17966 (both not significant; the DOM boundary rule still uses lag-15 BLOSUM62, and 6 genes — 2 DOM — shift under an alternative representative-ORF tie rule). For P027270 the 13! exact test gave p = 0.000971 (whole array; Bonferroni 8 tests 0.00777, 56 tests ≈ 0.0544) but D = +0.833 was not significant in any of 9 conditions (full-length p = 0.07828); the terminal-position contribution was +2.930 of +15.385 (19.05%). First-unit heterogeneity (31/33 = 93.9%; starts_M = 1 16/16 = 100%) retained across Met-start genes but with low cross-gene conservation (unit 1 mean 0.975 vs composition-preserving random expectation 0.883; internal 3.342 vs 1.313) and low consensus match (unit 1 median 1.00 of 15 vs internal 7.94; LOO 6.34); only P023380 starts its array at the ORF start. The sequence axis is **closed** pending independent structural information.

**Conclusion.** AF3 supports a foldable 15-aa repeat array whose **local helical units tolerate unit permutation** in both homologs (P021970 array pLDDT unchanged, 75.3–75.8; P027270 79.5–80.1, only −3.5) while the array–array PAE (a relative-placement prediction-confidence metric) rises when units are reordered in both homologs (PAE array–array: P021970 +5.4 Å; P027270 +8.6–8.8 Å, 12.70 → 21.30–21.50 Å; exploratory descriptive separation 5/5 in each), and whose folding prediction confidence **drops markedly under residue-level shuffling** (array pLDDT 46.5–47.9; exploratory descriptive separation 5/5). The `WYR` nuclease-like domain folds as an independent globular domain — even when expressed alone (pTM 0.70–0.73; pLDDT 81.19–82.08) — but is **not predicted to pack onto the array** (array–domain PAE 29.4–31.5 Å; array–domain Cα contacts <8 Å: 0–3 in P021970 full apo, 0 otherwise); yet the array/linker context is associated with **higher domain prediction confidence** (+5.2 pLDDT, domain–domain PAE 3.0–3.3 vs 7.5–8.4 Å; prediction confidence only, not a stability measurement). The independent homolog P027270 reaches a stronger array self-alignment (**PAE 12.70 Å, array pLDDT 82.63–83.68**). However, **even the P021970 full-apo array is only moderately confident** (PAE array–array 21.9–22.4 Å; pTM 0.41–0.43, below 0.5): a fixed, rigid 20-helix solenoid is **not established**. Because the 16–18 nt target sequence, the 408 editing sites and the 62.7-kb mitogenome remain public-unavailable, **target binding, RNA-versus-dsDNA preference, shifted-site control and the helix-to-3-nt recognition code were not tested**; we did not fabricate targets. The `ranking_score` inversion is an expected rank–interface-metric discordance under the official single-chain formula (not an algorithm defect) and a general caution for disorder-heavy single-chain AF3 comparisons: **use region pLDDT and block PAE, not the raw ranking_score**. On the independent sequence axis (new §4), family-wide adjacent-repeat similarity increase was not statistically replicated in new *Arcella intermedia* homologs (Primary 33 D = +0.1613, p = 0.10278; DOM 14 D = +0.1764, p = 0.17966), and the data do not support a conserved common N-terminal capping repeat; the sequence axis is closed pending independent structural information. No wet-lab data.

**Keywords:** Claude Conjecture #93 · *Arcella intermedia* · testate amoeba · 15-aa helical-repeat protein · nuclease-like WYR domain · EukProt v3 EP01124 · P021970 · P027270 · domain-only construct · AlphaFold 3 · AlphaFold Server · template-free · composition-matched shuffle control · helix-unit swap · `ranking_score` disorder-term discordance · exploratory descriptive separation · sequence-axis closure · structural audit

---

### Document information

| Item | Value |
| --- | --- |
| Title | Independent computational audit of Claude Conjecture #93 — *Arcella intermedia* 15-aa helical-repeat protein P021970: a six-condition, 30-model AlphaFold 3 template-free test (P021970 full-apo / helix-swap / array-shuffle ladder + independent homolog P027270 full-apo and helix-swap) |
| Author | Gilboda (@gilboda1), Ph.D. · ORCID 0009-0007-7658-6561 |
| Version · resource type | v1.1.0 (local major revision; published record v1.0.0) · **Preprint** (computational; not peer reviewed; no wet-lab data) |
| DOI | [10.5281/zenodo.25709392](https://doi.org/10.5281/zenodo.25709392) (v1.0.0 Version DOI) · [10.5281/zenodo.25709391](https://doi.org/10.5281/zenodo.25709391) (Concept DOI) · companion methodology preprint [10.5281/zenodo.25705162](https://doi.org/10.5281/zenodo.25705162) — v1.1.0 is a local revision; DOI unchanged, not deposited |
| Status | published record v1.0.0 — GitHub Release `v1.0.0` (id 500508616); Zenodo record 25709392 (v1.0.0). **v1.1.0 local major revision — not pushed; no v1.1.0 Release/tag/Zenodo record** |
| **업데이트** | **업데이트: 2026-12-28 22:00 KST** |
| Data date | 2026-12-28 (KST): Phase-1 snapshot (13:45–14:16 KST) + AF3 outputs (P021970 three arms; P027270 full apo and helix-swap; 6 folders × 5 models) + Phase-3 sequence-axis rounds 1–4 (2026-12-28) |
| Conjecture | Claude Conjecture #93, Version 1, released 2026-12-17T16:19:47Z, status conjecture (Open), content_sha256 `15046e6a66e90ce663ce717923eee8cf71f60970213826a82d094e97558aee7f` |
| Representative proteins | `EP01124_Arcella_intermedia_P021970` (507 aa; 20 × 15-aa array; WYR 336; motif2 432) · `EP01124_Arcella_intermedia_P027270` (427 aa; 13 × 15-aa array; WYR 236; motif1 323; motif2 334) |
| AF3 inputs | 6 submitted job-request JSONs (v3, dialect `alphafoldserver`, all `useStructureTemplate: false`): P021970 full apo (**93001**), P021970 helix-swap (**93002**), P021970 array-shuffle (**93003**), P027270 full apo (**93004**), P027270 helix-swap (**93005**), P021970 domain-only (**93007**, residues 336–507, 172 aa) — 5 models each = **30 models** |
| Templates | **No `templates/` directory in any of the 6 output folders; 0 `_ma_template` rows in 30/30 mmCIF files**; `useStructureTemplate: false` in 6/6 job requests (inference-time template blocking only; MSA and learned model memory retained) |
| Chain map (verified per model) | **A = protein** (507 aa for the three P021970 arms; 427 aa for the two P027270 arms; 172 aa for P021970 domain-only) — single chain, sequence identical to the packaged input |
| Region blocks (1-based) | P021970: array 1–300 · linker 301–334 · domain 335–507 (WYR 336; sequence-defined units 2–301) · P027270: array 3–198 · linker 199–235 · domain 236–427 (WYR 236; sequence-defined units 3–197) |
| Licence | text, tables, figures CC BY 4.0 (`LICENSE`, `LICENSE-DATA`); AF3-derived metrics under the AlphaFold Server Output Terms of Use (`terms_of_use.md`) |
| Honest-scope note | 0 prior audits in the searched public indexes (scoped; not a priority claim); no wet-lab data; 16–18 nt target / 408 editing sites / 62.7-kb mitogenome unavailable → target binding not tested; P021970 full-apo array–array PAE is itself high (21.9–22.4 Å) and pTM 0.41–0.43 → rigid solenoid not established; `ranking_score` 0.62–0.63 for the low-confidence array-shuffle m0–m2 outranks full-apo 0.54–0.56 and P027270 full-apo 0.57–0.61 (m0 also exceeds every P027270 helix-swap 0.57–0.62) → expected rank–interface discordance under the official formula (0.8·ipTM + 0.2·pTM + 0.5·fraction_disordered − 100·has_clash; not an algorithm defect); `has_clash = 0.0` refers to the official global clash threshold (>50% of chain residues or >100 clashing atoms) and is consistent with 0 non-bonded pairs <2.0 Å (minimum 2.08–2.53 Å); single seed per condition → 5 models are pseudo-replicates (effective n = 1/condition) and 5/5-type separations are exploratory descriptive; sequence axis (new §4) closed |
| Phase-3 sequence data | 175 ORFs / 124 Trinity genes (EukProt v3 EP01124; excluding P021970, P027270 and P027270's 3 same-gene isoforms); primary N ≥ 10 = 33 genes (P1+DOM 19, DOM 14), secondary 5–9 = 83 genes, below5 <5 = 8 genes; fixed boundary rule R; `data/phase3/phase3_extra_homologs_repeats.fasta` (124 gene-representative records) · `data/phase3/phase3_extra_homologs_metadata.tsv` (175 ORF rows) |

**Version history**

| Version | Date · update | Changes |
| --- | --- | --- |
| **v1.1.0** | 2026-12-28 · **업데이트: 2026-12-28 22:00 KST** | **Local major revision (not pushed; v1.0.0 Release and DOI 10.5281/zenodo.25709392 unchanged; no v1.1.0 Release or Zenodo record).** **Axis 1 — new §4 (Phase-3 independent sequence-axis rounds 1–4, 2026-12-28):** P021970 adjacent exact identity 76 vs random expectation 66.41 (+14.4%), Helix Swap 61 (lower 18.89%), one-sided p = 0.05388 (both ends fixed 0.17214); P027270 58 vs 42.62 (+36.1%), Helix Swap 39 (lower 25.64%), exact DP permutation over all 13! = 6,227,020,800 orders p = 0.000971 (both ends 0.003556; first 2 fixed 0.019111; first 3 fixed 0.035606; first 2 removed 0.043717; first 3 removed 0.052159; first 4 removed 0.050072; Bonferroni 8 tests 0.00777 / both ends 0.02845; 56 tests ≈ 0.0544 → exploratory only, confirmatory claim withheld). Round 3: D = Lag-1 − Lag-2, P027270 +0.833, all 9 conditions p > 0.05 (full 0.07828; first 3 removed 0.28296; first 4 removed 0.34691); P021970 −0.111 (p = 0.60559); score decomposition (mathematical, not causal) P027270 excess +15.385 = terminal +2.930 (19.05%; N +3.510, C −0.580) + residual +12.455 (80.95%), P021970 terminal 43.29%; Phase-1 selection bias stated (45-aa sliding-window lag-15 BLOSUM62 ≥0.5 × 5 windows). Round 4: new EP01124 homologs 175 ORFs / 124 Trinity genes, primary N ≥ 10 = 33 genes (seed 930301, 100,000 permutations, first two units removed): Primary 33 Lag-1 5.0051, Lag-2 4.8439, D = +0.1613, 21/33 positive, p = 0.10278; DOM 14 Lag-1 5.0638, Lag-2 4.8873, D = +0.1764, 9/14 positive, p = 0.17966 (both not significant; DOM still uses lag-15 BLOSUM62 in rule R; 6 genes — 2 DOM — sensitive to representative-ORF tie rule). Round 4 follow-up: 31/33 (93.9%) unit-1 mismatch (median 14.143) > internal (10.255), difference +3.464; starts_M = 1 16/16 (100%) 14.00 vs 10.59 (+3.47; starts_M = 0 17 genes 14.14 vs 10.25, 15/17); consensus match unit 1 1.00 (6/16 at 0/15), unit 2 3.00, internal 7.94 (LOO 6.34; 14/16); cross-gene mean exact match vs composition-preserving random expectation: unit 1 0.975 vs 0.883 (≥5-position matching pairs only among YY-repeat-start P001373, P029416, P007808), unit 2 1.492 vs 1.048, internal 3.342 vs 1.313; only P023380 starts its array at ORF start 0, other 15 start 3–96 aa downstream; sequence axis closed (verbatim Korean closure conclusion). `data/phase3/` two files added (`phase3_extra_homologs_repeats.fasta`, `phase3_extra_homologs_metadata.tsv`). **Axis 2 — Major Revision terminology/statistics corrections:** single-seed pseudo-replication (5 diffusion samples per condition = effective n = 1/condition; condition and seed effects not separable) stated first; 5/5-type separations demoted to exploratory descriptive separation; stabilisation/collapse/binding wording replaced by prediction-confidence increase/decrease; P021970 full-apo array–array PAE 21.9–22.4 Å stated as already high; `ranking_score` inversion framed as an expected rank–interface-metric discordance under the official formula (0.8·ipTM + 0.2·pTM + 0.5·fraction_disordered − 100·has_clash; not an algorithm defect); `has_clash = 0.0` framed against the official global clash threshold (>50% of chain residues or >100 clashing atoms); `useStructureTemplate: false` clarified as inference-time template blocking (MSA and learned model memory retained). **AF3 30-model CSV/JSON numbers, results/*.csv, results/*.json and figures unchanged.** |
| **v1.0.0** | 2026-12-28 (v1.0.0 build 16:31 KST; DOI record 16:45 KST; header typo fix 20:26 KST) | First build of the #93 package (published as GitHub Release v1.0.0 id 500508616 and Zenodo record 25709392; Version DOI 10.5281/zenodo.25709392; Concept DOI 10.5281/zenodo.25709391). Phase-1 recheck (EukProt v3 EP01124 re-scan: 406 motif2 proteins / 408 sites vs 50.52 expected = 8.08×; P021970 lag-15 phase 0 +4.21, shuffle −0.51; P027270 +5.50, shuffle −0.48; P021970[12:507] = Ribeiro 2020 Contig_6905 100%). Six AF3 conditions × 5 models = **30 models** (P021970 full apo 93001; helix-swap 93002; array-shuffle 93003; P027270 full apo 93004; P027270 helix-swap 93005; P021970 domain-only 93007), all template-free (`_ma_template` 0 rows). All metrics recomputed from mmCIF/full-data/summary confidences into `results/verified_numbers.json`. Figures 1–4 (300 dpi PNG + PDF), 30-model table (Appendix A), verdict table (Appendix B), Korean typeset `MANUSCRIPT_KO.pdf`. |
| — | **업데이트: 2026-12-28 22:00 KST** | Document update timestamp — recorded identically on the cover, the document-information table, every page header/footer, this version history, README and CITATION.cff. |

---

## 1. Introduction

### 1.1 What Conjecture #93 claims and what the public record shows

Claude Conjecture #93 [1] states: *"Helical-repeat proteins of some testate amoebae may mark sites where editing adds adenosines to mitochondrial RNA"*; its card reads: *"A minority of these proteins are predicted to target the sequence 16–18 nucleotides upstream of sites where mitochondrial RNA gains an extra adenosine."* The public page reports 408 confirmed editing sites (147 A · 185 U · 40 C · 36 G), RNA read doublets 144,127 versus singlets 325, template-strand breaks in 367 of 408 sites, ~120 helix-array genes across three sequencing projects (≥70 of 116 inspected with a nuclease motif, ≥20 with a ligase motif), two nuclease-motif regular expressions (`E[LMIVF]D[IVL]` and `[ALIV][FILVM]E[YF][QNHD]G`), a first-pass recognition code matching 8 of 90 arrays best to 16–18 nt upstream of confirmed doubled-A sites (top-four 15 vs 4.3), a second scorer (106 arrays vs 240 scrambled codes; 30 of 534 sites top-four), 129 additional doubled-A sites, pooled relatives (421 proteins, 815 sites; shifted control z = 7.7, helix-swap z = 8.5, free-distance z = 11.2), a code refit (1,025 proteins, 149 exact; 136 of 149 proteins in other lineages without the same helix; 16.2 helix-swap control), and phage-nuclease loci (38,012: 24,458 IMG/VR + 13,554 environmental assemblies). The page itself notes that the excess matches could reflect overfitting (blinded all-four P = 0.13), pseudoreplication across relatives, and that helix-array genes were tied to mitochondrial genomes only by co-occurrence (174 of 1,025 with nuclease motif). It uses no structure prediction.

The Phase-1 audit (`docs/phase1-audit-2026-12-28.md`) re-verified these 45 claim strings (45/45) and searched for the family in public sequence resources. The TSA `GIBP01` *A. intermedia* set (12,718 sequences) lacks the family because partial ORFs were filtered out; the EukProt v3 protein set `EP01124` (37,366 ORFs, Trinity assembly of SRR5396453, PRJNA380424) contains it: motif2 in **406 proteins** (expected 50.7 from amino-acid composition; 8.0×), with **119 proteins (69 Trinity genes, 34 complete ORFs)** passing the 15-aa periodicity criterion (45-aa sliding-window mean BLOSUM62(aᵢ, aᵢ₊₁₅) ≥ 0.5 for ≥5 consecutive windows). Two complete representatives were retained: **P021970** (507 aa: 20 × 15-aa helix array, 34-aa linker, 172-aa nuclease-like domain starting `WYR` at residue 336; motif2 at 432) and **P027270** (427 aa: 13 × 15-aa array, linker, 193-aa domain starting `WYR` at 236; motif1 at 323, motif2 at 334).

**Scoped prior-audit statement.** Public indexes were searched on 2026-12-28 (13:59–14:16 KST; DataCite covering Zenodo DOIs, GitHub repositories and issues, Europe PMC, OpenAlex, Crossref, two community leaderboards, web search; Zenodo's own API returned HTTP 403 and was replaced by DataCite): **no prior independent audit of #93 was found (0 teams)**. Only pre-existing literature and the original Ribeiro 2020 transcriptome data repository were found. This is not a priority claim.

### 1.2 Scope of this audit — 6 conditions × 5 models = 30 models

This is the Phase-2 computational test of the structural part of the claim. Two questions are testable with public data: (i) do the 15-aa helical-repeat arrays fold as ordered helical arrays at all, and does their fold depend on the **order** of the 15-aa units or of the residues (composition-matched controls); and (ii) does the `WYR` nuclease-like domain fold independently and dock onto the array. We therefore ran **six AlphaFold Server (AF3) [1] single-chain jobs × 5 models = 30 models**, every job template-free, and recomputed every metric from the output mmCIF coordinates, full-data PAE matrix and summary confidences with the scripts packaged here. The design is a **three-arm ladder on P021970** (full apo → helix-unit swap → array residue shuffle, all composition-matched), **two independent homolog replication arms on P027270** (full apo and helix-unit swap), and a **domain-only arm on P021970** (residues 336–507, 172 aa, seed 93007), added after their AF3 jobs were completed. The target-binding part of the conjecture (16–18 nt upstream sequence, RNA vs dsDNA, shifted-site control, recognition code) is **not testable** because the target sequences and the mitogenome are not public; we did not fabricate them. In this v1.1.0 revision we also add the independent sequence-axis rounds 1–4 of 2026-12-28 (§4): adjacent-repeat similarity permutation tests for P021970 and P027270 (rounds 1–3) and an independent replication attempt in new EukProt v3 EP01124 *A. intermedia* homologs (round 4; 175 ORFs / 124 Trinity genes; primary N ≥ 10 = 33 genes).

## 2. Methods

### 2.1 Phase 1 — public-record re-verification and independent re-scan

The full Phase-1 report is packaged as `docs/phase1-audit-2026-12-28.md`, the research snapshot values as `results/phase1_recheck.json` and the machine-readable Phase-1 summaries (`data/phase1/`-equivalent snapshot fields inside `results/verified_numbers.json → phase1_recheck.phase1_snapshot`). In this package `scripts/01_analyze_af3_30models.py` independently re-scanned the EukProt v3 `EP01124` FASTA (37,366 ORFs; 13,135,759 residues excluding terminal stops; 13,156,747 characters including stops) with the two motif regexes, computed the expected motif2 site count from the pooled amino-acid composition (position count = Σ(L−4)), computed the lag-15 BLOSUM62 phase scans of both proteins' arrays (15 phases; shuffle control = 200 residue shuffles preserving composition; seeds 93 and 932), verified the architecture residues and motif positions, and checked the P021970[12:507] ↔ Ribeiro 2020 `Am_tu_Aint_Contig_6905_length_1488_Arceint_OG5_228870` (495 aa) identity. Database-search facts (NCBI, UniProt, RCSB, Pfam HMM, ENA/SRA) are read from the Phase-1 snapshot (`results/verified_numbers.json → phase1_recheck.phase1_snapshot`) and were not re-queried live.

### 2.2 AlphaFold Server jobs, inputs, template-free verification and chain identity

Six single-chain jobs were submitted to AlphaFold Server (dialect `alphafoldserver`, version 3), one protein chain per job, `useStructureTemplate: false`, `count: 1`, 5 models per job (one seed per condition; these 5 models are diffusion samples sharing that seed — pseudo-replicates, effective n = 1 per condition). The 6 packaged `inputs/` JSONs are parse-equal to each run's `job_request.json` (6/6; `results/verified_numbers.json → input_checks`). No output folder contains a `templates/` directory, and the string `_ma_template` occurs **0 times in all 30 model mmCIFs** (checked line-by-line by script). Here `useStructureTemplate: false` means template blocking at inference only: MSA construction and learned model memory are retained (it is not a sequence-only or MSA-free prediction).

**Table 3. AF3 inputs, region blocks and output chains (6 conditions × 5 models = 30 models; all `useStructureTemplate: false`).**

| Key | Job name · seed | Protein (length) · blocks (1-based) | Sequence design | Models |
| --- | --- | --- | --- | --- |
| **F** | `AF3_93_P021970_full_apo` · **93001** | P021970 (507 aa) · array 1–300 / linker 301–334 / domain 335–507 | native full-length apo (reference arm) | 5 |
| **H** | `AF3_93_P021970_helixswap` · **93002** | P021970 (507 aa) · same blocks | 20 × 15-aa helix units reordered (permutation [8,18,9,17,10,5,15,11,1,13,2,7,14,20,6,3,4,12,19,16]); unit multiset & composition identical; outside array identical | 5 |
| **S** | `AF3_93_P021970_arrayshuffle` · **93003** | P021970 (507 aa) · same blocks | 300-aa array residue-shuffled (272/300 positions differ); composition identical; outside array identical | 5 |
| **P2** | `AF3_93_P027270_full_apo` · **93004** | P027270 (427 aa) · array 3–198 / linker 199–235 / domain 236–427 | independent second homolog full-length apo | 5 |
| **P2H** | `AF3_93_P027270_helixswap` · **93005** | P027270 (427 aa) · same blocks | 13 × 15-aa helix units reordered (permutation [4,3,5,8,6,1,12,7,10,13,11,2,9]); unit multiset & composition identical; outside array identical | 5 |
| **DO** | `AF3_93_P021970_domain_only` · **93007** | P021970 residues 336–507 (172 aa) · domain 1–172 (no array, no linker) | `WYR` nuclease-like domain alone (starts `WYRISRKQML…`) | 5 |

**Sequences.** P021970 (507 aa): `MFIGLCEKEAPGLLRT…NEGTLKNEA` — 20 units begin at residue 2 (`FIGLCEKEAPGLLRT`, `QHTSLKQHNQQKGTV`, … `NYLKHKEDRRIFFLT`); `WYR` at residue 336; motif2 at 432. P027270 (427 aa): 13 units begin at residue 3 (`VKRCAVSYQHGLKGV`, `EGLSKDEKSREWHRV`, … `YRVRNKAVVDEKNRL`); `WYR` at residue 236; motif1 at 323; motif2 at 334. Full sequences are in `inputs/CONJ93_representatives.fasta` and the packaged JSONs.

**Template-free and chain verification (30/30 models).** `useStructureTemplate: false` in 6/6 submitted job requests; 0 `templates/` directories; 0 `_ma_template` rows in 30/30 mmCIFs. Chain A was verified per model: the CA sequence from the mmCIF equals the packaged input sequence (507 aa, 427 aa, or 172 aa for domain-only), residue numbers are 1…N, token and atom chain IDs are all `A`, and the full-data PAE matrix is N × N with token_res_ids 1…N (`results/verified_numbers.json → chain_verification` 30/30 verified).

### 2.3 Region definitions, metrics and statistics

**Region blocks (1-based inclusive).** P021970: array 1–300, linker 301–334, domain 335–507 (the sequence-defined 20 × 15-aa units span residues 2–301 and `WYR` begins at 336; the block convention follows the task brief / Phase-1 0-based slices shifted by one residue). P027270: array 3–198, linker 199–235, domain 236–427 (sequence-defined 13 × 15-aa units span 3–197; `WYR` begins at 236). A boundary-sensitivity check (`results/verified_numbers.json → boundary_sensitivity`) shows the difference between block-aligned and unit-aligned array pLDDT means is ≤0.15 pLDDT in every condition; no conclusion changes.

**AF3 confidence.** pTM, ranking_score, fraction_disordered and has_clash are read from `summary_confidences_*.json`. **pLDDT** is recomputed from mmCIF B-factors: per residue, the mean pLDDT over all atoms of the residue; a region's pLDDT is the mean of its per-residue means (median also recorded). **PAE** is the full-data N × N matrix: a within-region PAE is the median over all pairs of that region (including the diagonal, as in the Phase-1 brief); the array–domain PAE is the median over array rows × domain columns. **Structural geometry** from Cα coordinates: radius of gyration, end-to-end distance, maximum Cα span, within-array Cα contacts <8 Å (|i−j| ≥ 4), array–domain Cα contacts <8 Å and the minimum array–domain heavy-atom distance. **Clash scan:** non-bonded heavy-atom pairs <2.0 Å with |sequence index difference| ≥ 2 and the minimum such distance. **ranking_score formula:** for single-chain AF3 jobs `iptm` is NaN and `ranking_score = pTM + 0.5 × fraction_disordered − 100 × has_clash` (Google DeepMind `alphafold3` `src/alphafold3/model/confidences.py`, `_IPTM_WEIGHT = 0.8`, `_FRACTION_DISORDERED_WEIGHT = 0.5`, `_CLASH_PENALIZATION_WEIGHT = 100.0`; documented in `docs/output.md`). All summary values are stored to 2 decimals, so the formula fit has max |residual| 0.01.

**Statistics.** The 5 models per condition share one seed and are pseudo-replicates, not biological replicates. Two-condition (5 vs 5) comparisons report ranges, means, whether the two 5-model ranges are non-overlapping (exploratory descriptive separation), the number of directional cross-pairs out of 25, and — only when separated — the exact two-sided permutation probability under exchangeability (2/252 = 0.00794). No p-value is attached to non-separated metrics.


### 2.4 Phase-3 independent sequence-axis methods (rounds 1–4, 2026-12-28)

**Round 1–2 (adjacent-repeat similarity permutation tests).** Units are the 15-aa repeat units of P021970 (20 units) and P027270 (13 units). The statistic is the sum over i = 1…N−1 of exact positional identity between adjacent units (unit i vs unit i+1). The null randomises the unit order while keeping the unit multiset and composition fixed. P021970 was tested with 100,000 Monte Carlo permutations; for P027270 an exact dynamic-programming test enumerated all 13! = 6,227,020,800 orders. Sensitivity conditions: both ends fixed, first 2 fixed, first 3 fixed, first 2 removed, first 3 removed, first 4 removed. Multiplicity was addressed with Bonferroni correction over 8 tests and over all 56 tests. The existing Helix Swap order was placed in the random distribution (percentile). Round 2 also tested three additional similarity metrics (BLOSUM62, charge, hydrophobicity).

**Round 3 (Lag-1 − Lag-2 decay statistic D; terminal-position decomposition; selection bias).** D = mean lag-1 exact matches − mean lag-2 exact matches (one-sided; exact over all 13! orders for P027270; 200,000 Monte Carlo permutations for P021970). Nine conditions were tested for P027270 (whole array; first unit fixed; first 1–2 fixed; first unit removed; first 2–4 removed; both ends fixed; both ends fixed after removing first 2) — all gave p > 0.05. The total adjacent-score excess (observed − random expectation) was decomposed arithmetically into the N-terminal and C-terminal position contributions and a residual arrangement effect; this is a mathematical decomposition of the test statistic, not a causal contribution rate. The Phase-1 selection criterion (45-aa sliding-window mean lag-15 BLOSUM62 ≥ 0.5 for ≥5 consecutive windows) was identified as a source of selection bias because it is built on the same lag-15 similarity being tested; the conditional permutation p is therefore not generalised as an independent evolutionary significance of the family.

**Round 4 (independent replication in new EP01124 homologs).** New 15-aa repeat homologs were extracted from EukProt v3 EP01124 (*A. intermedia*, 37,366 ORFs; `research/conjecture-93/phase3-homologs-2026-12-28.md`), excluding P021970, P027270 and P027270's three same-gene isoforms: **175 ORFs / 124 Trinity genes** (one representative ORF per gene; full extraction: 175 ORFs, primary N ≥ 10 = 45 ORFs / 33 genes, secondary 5–9 = 117 ORFs / 83 genes, below5 <5 = 13 ORFs / 8 genes). Boundaries were fixed before results by rule R (longest run of ≥5 consecutive 45-aa windows with mean lag-15 BLOSUM62 ≥ 0.5; phase scan; 15-aa grid; reproduces the two representatives' Phase-1 boundaries exactly). Selection routes: P1+DOM (Phase-1 periodic candidates, exploratory) and DOM (domain homology phmmer E ≤ 1e-3; among primary 33 genes: P1+DOM 19, DOM 14). The pre-specified primary analysis (seed **930301**, 100,000 permutations, α = 0.05, gene-level equal weight): first two repeat units removed; D = Lag-1 − Lag-2 as the single primary statistic; boundaries unchanged after results.

**Round 4 follow-up (starts_M = 1 subset).** Primary 33 genes were split by `starts_M` (an actual start Met in the ORF: starts_M = 1, n = 16 = complete 6 + 3prime_partial 10; starts_M = 0 (5′-partial), n = 17). Per gene: unit-1 mean mismatch (15 − exact matches) vs internal units (units 2…N−1); internal consensus per position from internal units; consensus match count out of 15 for unit 1, unit 2 and internal units; Leave-One-Out removal of self-reference for the internal consensus; cross-gene mean exact match for unit 1, unit 2 and middle units against a composition-preserving random expectation; and the distance of the array start from the ORF start. Two independent re-implementations (both-AI cross-recheck) agreed on 100% of the values.

## 3. Results

### 3.1 Phase-1 recheck — family recovery confirmed in EukProt v3 EP01124

**Table 5. Phase-1 recheck (independently recomputed in this package, `results/phase1_recheck.json`).**

| Item | Verified value |
| --- | --- |
| EukProt v3 `EP01124` (*A. intermedia*) | 37,366 ORFs · 13,135,759 residues excluding terminal stops (13,156,747 characters incl. stops) · Trinity assembly of SRR5396453 (PRJNA380424) |
| motif2 `[ALIV][FILVM]E[YF][QNHD]G` | **406 proteins / 408 sites** vs 50.52 expected from pooled composition → **8.08×** (Phase-1 report: 406 vs 50.7 = 8.0×) |
| motif1 `E[LMIVF]D[IVL]` | 2856 proteins (at chance) |
| 15-aa periodicity (Phase-1 snapshot) | 119 proteins (69 Trinity genes; 34 complete ORFs) of the 406 motif2 proteins pass a 45-aa sliding-window lag-15 BLOSUM62 mean ≥ 0.5 for ≥5 consecutive windows |
| P021970 architecture | 507 aa · 20 × 15-aa units (residues 2–301; phase 0 = residue 2) · `WYR` at 336 · motif2 at 432 · no motif1 |
| P021970 lag-15 BLOSUM62 | **phase 0 = +4.21**; other phases: max +3.21 (offset 4), six phases negative; shuffled control (200 shuffles, same composition) mean **-0.51** (SD 0.12; range -0.79…-0.11) |
| P027270 architecture | 427 aa · 13 × 15-aa units (residues 3–197; phase 0 = residue 3) · `WYR` at 236 · motif1 at 323 · motif2 at 334 |
| P027270 lag-15 BLOSUM62 | **phase 0 = +5.50**; max other +2.75; shuffled control mean **-0.47** (SD 0.15) |
| Independent assembly cross-check | P021970[12:507] (495 aa) is **100% identical** to Ribeiro 2020 `Am_tu_Aint_Contig_6905_length_1488_Arceint_OG5_228870` (1 match) |
| Template circularity | UniProt *A. intermedia* 0; AlphaFold DB 0; RCSB sequence search 0 hits; Pfam PF08373 (RAP) and PF24308 (DUF7487) hmmsearch 0 hits (E ≤ 1e-5) |
| Prior audits | 0 teams in the searched public indexes (2026-12-28, scoped; not a priority claim) |
| Unavailable inputs | 16–18 nt target sequence · 408 confirmed editing sites · 62.7-kb mitogenome (SRR38145046) · relatives' MAGs · 116 / 1,025 protein lists — **not public; not fabricated** |

**Correction to a Phase-1 wording.** The Phase-1 report stated that all non-zero phases of P021970 were ≤ +1.7. Our phase scan shows the dominant phase is +4.21 (phase 0), but two secondary phases are also positive (+3.21 at offset 4; +2.21 at offset 5) before six negative phases. The 15-aa periodicity conclusion is unchanged (dominant peak at the unit phase, +4.21 vs shuffled −0.51), but the wording is corrected here.

*(Figure 1 — `figures/fig1_periodicity_and_architecture.png`.)*

### 3.2 Template-free verification and chain mapping

- `useStructureTemplate: false` in 6/6 submitted job requests; **0 `templates/` directories**; **0 `_ma_template` rows in 30/30 mmCIF files**. This flag blocks structural templates at inference only; MSA and learned model memory are retained.
- Chain mapping verified in 30/30 models: single chain **A = protein** (507 aa for the P021970 arms; 427 aa for the P027270 arms; 172 aa for P021970 domain-only), CA sequence identical to the packaged input, PAE N × N, all token/atom chain IDs `A`.
- Packaged inputs are parse-equal to each run's `job_request.json` (6/6); seeds 93001–93007.
- Full-data PAE matrices are internally consistent with summary `chain_pair_pae_min` (single-chain diagonal).

### 3.3 The P021970 three-arm ladder — order matters for the array, not for local helicity

**Table 6. P021970 three-arm summary (ranges over 5 models each; all template-free).**

| Metric (5 models each) | **F** full apo · 93001 | **H** helix-swap · 93002 | **S** array-shuffle · 93003 |
| --- | --- | --- | --- |
| Array pLDDT (mean per residue) | **73.78–75.66** | **75.30–75.81** | **46.49–47.86** |
| Array pLDDT median | 76.35–78.58 | 76.56–77.33 | 45.94–47.50 |
| Linker pLDDT | 76.05–76.88 | 74.78–75.16 | 67.42–69.67 |
| Domain pLDDT (median) | **85.88–87.31** (89.28–90.59) | **87.00–87.51** (90.16–90.62) | **79.92–81.44** (84.17–86.04) |
| Whole-protein pLDDT | 78.41–79.29 | 79.26–79.76 | 59.88–60.30 |
| **PAE array–array median (Å)** | **21.90–22.40** | **27.30–27.90** | **29.30–30.30** |
| PAE array–array mean (Å) | 19.9–20.2 | 22.4–22.6 | 25.7–26.5 |
| PAE domain–domain median (Å) | **3.00–3.30** | **3.00–3.10** | **3.50–3.80** |
| PAE array→domain median (Å) | 30.80–31.30 | 31.40–31.50 | 30.90–31.30 |
| pTM | 0.41–0.43 | 0.41–0.42 | 0.40–0.41 |
| ranking_score | 0.54–0.56 | 0.52–0.53 | 0.49–0.63 |
| fraction_disordered | 0.26–0.29 | 0.20–0.23 | 0.18–0.46 |
| Array radius of gyration (Å) | 53.3–59.4 | 47.4–59.8 | 35.0–42.0 |
| Array max Cα span (Å) | 181–205 | 159–197 | 119–145 |
| Array–domain Cα contacts <8 Å | 0–3 | 0 | 0 |
| Array–domain min Cα distance (Å) | 7.3–11.7 | 19.6–21.4 | 9.8–13.2 |
| Array–domain min heavy-atom distance (Å) | 2.30–4.53 | 10.91–17.78 | 3.88–9.52 |

**Model-range separation (5 vs 5; exploratory descriptive separation only — the 5 models per condition share one seed, effective n = 1 per condition; an exact two-sided permutation p = 2/252 = 0.00794 is given only when the ranges do not overlap and is descriptive under exchangeability).**

- **Full apo vs helix-swap (exploratory):** array pLDDT is *not* separated (73.78–75.66 vs 75.30–75.81; 21/25 cross-pairs favour helix-swap); domain pLDDT is not separated (85.88–87.31 vs 87.00–87.51); but **PAE array–array shows a full model-range separation (exploratory descriptive, 5/5)** (21.90–22.40 vs 27.30–27.90 Å; +5.4 Å; 30/30) and **linker pLDDT is lower** in helix-swap (76.05–76.88 vs 74.78–75.16; 30/30). So reordering the 20 helix units leaves local helical prediction confidence essentially intact while the array–array PAE — a relative-placement prediction-confidence metric — rises by 5.4 Å and linker pLDDT falls: array order affects AF3's relative-placement prediction confidence. This is not higher-order structure destruction: the P021970 full-apo array–array PAE is itself high (21.9–22.4 Å).

- **Full apo vs array-shuffle:** full model-range separation (exploratory descriptive 5/5) in array pLDDT (73.78–75.66 vs 46.49–47.86; −27.7 on means), linker pLDDT, domain pLDDT, PAE array–array (higher in shuffle: +7.7 Å), PAE domain–domain, radius of gyration, and max Cα span; pTM is not separated (0.41–0.43 vs 0.40–0.41).

- **Helix-swap vs array-shuffle:** full model-range separation (exploratory descriptive 5/5) in array pLDDT (75.30–75.81 vs 46.49–47.86), linker pLDDT, domain pLDDT, PAE array–array, PAE domain–domain and radius of gyration.

**Interpretation of the ladder.** (i) Residue-level shuffling of the 300-aa array is associated with a marked **drop in array prediction confidence** (array pLDDT 46.5–47.9; array pLDDT median 45.9–47.5) and also lowers the domain (79.9–81.4) and linker (67.4–69.7) pLDDT. (ii) Unit permutation (same 20 units, same composition) leaves local helical pLDDT essentially unchanged (75.3–75.8) but raises the array–array PAE by 5.4 Å (21.9–22.4 → 27.3–27.9 Å) and lowers linker pLDDT by ~1.3 points: array **order** affects AF3's relative-placement prediction confidence. (iii) Even in the **full apo** arm, the array–array PAE median is itself high (21.9–22.4 Å) and pTM is 0.41–0.43 (<0.5): the unit-order effect is a change in prediction confidence from an already-moderate baseline, not destruction of a well-established higher-order structure; a rigid 20-helix solenoid is still **not established**. (iv) The `WYR` domain is predicted with high confidence in every arm (domain pLDDT 85.9–87.3; domain–domain PAE 3.0–3.3 Å), but it is not predicted to pack against the array: the array–domain PAE median is 30.8–31.3 Å, Cα contacts <8 Å are 0–3 (0 in 3 of 5 models), and the closest array–domain Cα distances are 7.3–11.7 Å, at the periphery.

### 3.4 Independent homolog P027270 full apo — stronger array self-alignment

**Table 7. P027270 full-apo summary (seed 93004, 427 aa, 5 models) versus P021970 full apo.**

| Metric (5 models each) | **P2** P027270 full apo · 93004 | **F** P021970 full apo · 93001 |
| --- | --- | --- |
| Array pLDDT (median) | **82.63–83.68** (86.34–87.11) | 73.78–75.66 (76.35–78.58) |
| Linker pLDDT | **79.99–80.42** | 76.05–76.88 |
| Domain pLDDT (median) | 81.71–82.18 (88.42–88.63) | 85.88–87.31 (89.28–90.59) |
| Whole-protein pLDDT | 81.98–82.35 | 78.41–79.29 |
| **PAE array–array median (Å)** | **12.70 (identical in all 5 sampled models)** | 21.90–22.40 |
| PAE domain–domain median (Å) | 4.00 | 3.00–3.30 |
| PAE array→domain median (Å) | 29.40–29.50 | 30.80–31.30 |
| pTM | **0.49–0.50** | 0.41–0.43 |
| ranking_score | 0.57–0.61 | 0.54–0.56 |
| fraction_disordered | 0.15–0.22 | 0.26–0.29 |
| Array radius of gyration (Å) | 39.8–40.9 | 53.3–59.4 |
| Array max Cα span (Å) | 122–128 | 181–205 |
| Array–domain Cα contacts <8 Å | 0 | 0–3 |
| Array–domain min Cα distance (Å) | 13.9–21.4 | 7.3–11.7 |
| Array–domain min heavy-atom distance (Å) | 8.04–16.85 | 2.30–4.53 |

All eight listed comparisons between P027270 full apo and P021970 full apo show full model-range separation (exploratory descriptive 5/5): P027270 has higher array pLDDT (+8.5 on means), higher linker pLDDT, higher pTM, higher ranking_score, a larger domain pLDDT median, and **much lower array–array PAE (12.70 vs 21.9–22.4 Å; −9.5 Å)**; P021970 has higher domain pLDDT mean (85.9–87.3 vs 81.7–82.2) and its domain–domain PAE is lower (3.0–3.3 vs 4.00 Å). Although the P027270 array is shorter (13 units, 195 aa; Rg 39.8–40.9 Å vs 53.3–59.4 Å), its array–array PAE of 12.70 Å in all 5 sampled models is a **much stronger self-aligned array signal than P021970's**, and its N-terminal two units are less confident (unit 1 = 49.3, unit 2 = 72.4, units 3–13 = 81.3–88.9 mean pLDDT). P027270's array–domain PAE is 29.4–29.5 Å and Cα contacts are 0/5 models: its domain is also not predicted to pack onto the array.

**Table 7b. P027270 helix-swap (seed 93005) versus P027270 full apo (seed 93004) — second-homolog order control.**

| Metric (5 models each) | **P2H** P027270 helix-swap · 93005 | **P2** P027270 full apo · 93004 |
| --- | --- | --- |
| Array pLDDT (median) | **79.51–80.09** (81.00–81.62) | **82.63–83.68** (86.34–87.11) |
| Linker pLDDT | 78.63–79.42 | 79.99–80.42 |
| Domain pLDDT (median) | 82.61–83.28 (89.00–89.53) | 81.71–82.18 (88.42–88.63) |
| **PAE array–array median (Å)** | **21.30–21.50** | **12.70** |
| PAE domain–domain median (Å) | 3.40–3.50 | 4.00 |
| PAE array→domain median (Å) | 30.80–31.10 | 29.40–29.50 |
| pTM | 0.50 | 0.49–0.50 |
| ranking_score | 0.57–0.62 | 0.57–0.61 |
| fraction_disordered | 0.15–0.23 | 0.15–0.22 |
| Array radius of gyration (Å) | 40.4–43.1 | 39.8–40.9 |
| Array max Cα span (Å) | 134–147 | 122–128 |
| Array–domain Cα contacts <8 Å | 0 | 0 |
| Array–domain min Cα distance (Å) | 13.5–20.7 | 13.9–21.4 |

**Second-homolog order control — the PAE effect is reproduced.** Reordering the 13 helix units of P027270 (same unit multiset and composition; 140/195 array positions differ) keeps the array pLDDT high (**79.51–80.09**, only −3.5 vs full apo; exploratory descriptive separation 5/5) and leaves pTM (0.50) and ranking_score (0.57–0.62) not separated, but **raises the array–array PAE from 12.70 to 21.30–21.50 Å (+8.6–8.8 Å; exploratory descriptive separation 5/5)** and raises the array–domain PAE slightly (29.4–29.5 → 30.80–31.10 Å; exploratory descriptive separation 5/5). The linker pLDDT falls (79.99–80.42 → 78.63–79.42; exploratory descriptive separation 5/5), while the domain pLDDT is slightly higher (82.61–83.28 vs 81.71–82.18; exploratory descriptive separation 5/5) and domain–domain PAE slightly lower (3.40–3.50 vs 4.00 Å; exploratory descriptive separation 5/5) — the domain fold is independent of array order. Its array–domain Cα contacts are 0/5 and minimum Cα distance 13.5–20.7 Å: the domain is still not predicted to pack onto the array. **The array–array PAE effect of helix-unit order is thus seen in 2/2 independent homologs (P021970 +5.4 Å; P027270 +8.6–8.8 Å; both exploratory descriptive separation 5/5; single seed each).**

*(Figure 2 — `figures/fig2_3arm_plddt_and_pae_ladder.png`.)*

### 3.5 P021970 domain-only — the repeat array/linker is associated with higher WYR-domain prediction confidence

**Table 7c. P021970 domain-only (seed 93007, 172 aa, 5 models) versus the same WYR domain inside the P021970 full-apo arm (seed 93001).**

| Metric (5 models each) | **DO** P021970 domain-only · 93007 | **F** domain block (335–507) in P021970 full apo · 93001 |
| --- | --- | --- |
| Domain pLDDT (median) | **81.19–82.08** (86.16–87.07) | **85.88–87.31** (89.28–90.59) |
| Whole-protein pLDDT | 81.19–82.08 | 78.41–79.29 |
| **PAE domain–domain median (Å)** | **7.50–8.40** | **3.00–3.30** |
| PAE domain–domain mean (Å) | 8.6–9.7 | 3.9–4.4 |
| pTM | **0.70–0.73** | 0.41–0.43 |
| ranking_score | **0.71–0.74** | 0.54–0.56 |
| fraction_disordered | 0.01–0.05 | 0.26–0.29 |
| Domain radius of gyration (Å) | 18.28–18.55 | 18.15–18.25 |
**The domain-only construct (P021970 residues 336–507, starting `WYR`) is predicted with high confidence on its own**: pTM 0.70–0.73, ranking 0.71–0.74, fraction_disordered 0.01–0.05, domain pLDDT 81.19–82.08 (median 86.16–87.07), PAE domain–domain median 7.50–8.40 Å. Compared with the same WYR domain inside the full-length P021970 arm, the isolated domain has **lower pLDDT (−5.2 on means: 81.49 vs 86.70; exploratory descriptive separation 5/5) and a looser domain–domain PAE (+4.5–5.4 Å: 7.50–8.40 vs 3.00–3.30 Å; exploratory descriptive separation 5/5)**, while its pTM and ranking_score are much higher (0.70–0.73 vs 0.41–0.43) because a single-domain protein packs internally without a flexible array. The isolated domain is statistically indistinguishable in pLDDT from the domain inside the **array-shuffle** arm (79.92–81.44; not separated; 20/25 cross-pairs favour domain-only) and from the P027270 full-apo domain (81.71–82.18; not separated), and slightly below the P027270 helix-swap domain (82.61–83.28; exploratory descriptive separation 5/5). **Interpretation (prediction-confidence only):** the original 15-aa repeat array and linker are associated with **~+5 pLDDT higher WYR-domain prediction confidence and ~5 Å tighter domain–domain PAE** (e.g. via the linker tether/excluded volume); the domain does not need the array to be predicted as a folded domain, but its prediction confidence is higher with it — and shuffling the array (array-shuffle) brings the domain down to the isolated-domain confidence level. This is an AF3 confidence comparison, not a stability or binding measurement.

*(Figure 4 — `figures/fig4_domain_only_stabilization.png`.)*

### 3.6 The `ranking_score` disorder-term discordance — low-confidence array-shuffle models outrank full-apo and P027270 models under the official formula (not an algorithm defect)

**Table 8. Per-model ranking decomposition (all 30 models; `results/verified_numbers.json → ranking_trap.per_model`).**

| Condition | Model | pTM | fraction_disordered | ranking_score | pTM + 0.5×fd | residual | array pLDDT |
| --- | :-: | ---: | ---: | ---: | ---: | ---: | ---: |
| P021970 full apo | m0 | 0.42 | 0.29 | **0.56** | 0.565 | -0.005 | 73.78 |
| P021970 full apo | m1 | 0.43 | 0.27 | **0.56** | 0.565 | -0.005 | 75.00 |
| P021970 full apo | m2 | 0.42 | 0.27 | **0.55** | 0.555 | -0.005 | 74.03 |
| P021970 full apo | m3 | 0.41 | 0.26 | **0.55** | 0.540 | +0.010 | 75.21 |
| P021970 full apo | m4 | 0.41 | 0.26 | **0.54** | 0.540 | +0.000 | 75.66 |
| P021970 helix-swap | m0 | 0.42 | 0.23 | **0.53** | 0.535 | -0.005 | 75.62 |
| P021970 helix-swap | m1 | 0.42 | 0.23 | **0.53** | 0.535 | -0.005 | 75.62 |
| P021970 helix-swap | m2 | 0.42 | 0.22 | **0.53** | 0.530 | +0.000 | 75.81 |
| P021970 helix-swap | m3 | 0.42 | 0.20 | **0.52** | 0.520 | +0.000 | 75.30 |
| P021970 helix-swap | m4 | 0.41 | 0.21 | **0.52** | 0.515 | +0.005 | 75.48 |
| P021970 array-shuffle | m0 | 0.40 | 0.46 | **0.63** | 0.630 | +0.000 | 46.53 |
| P021970 array-shuffle | m1 | 0.41 | 0.44 | **0.62** | 0.630 | -0.010 | 47.20 |
| P021970 array-shuffle | m2 | 0.41 | 0.43 | **0.62** | 0.625 | -0.005 | 46.49 |
| P021970 array-shuffle | m3 | 0.41 | 0.23 | **0.52** | 0.525 | -0.005 | 47.32 |
| P021970 array-shuffle | m4 | 0.40 | 0.18 | **0.49** | 0.490 | +0.000 | 47.86 |
| P027270 full apo | m0 | 0.50 | 0.22 | **0.61** | 0.610 | +0.000 | 82.63 |
| P027270 full apo | m1 | 0.50 | 0.19 | **0.59** | 0.595 | -0.005 | 83.51 |
| P027270 full apo | m2 | 0.50 | 0.17 | **0.58** | 0.585 | -0.005 | 83.54 |
| P027270 full apo | m3 | 0.49 | 0.17 | **0.58** | 0.575 | +0.005 | 83.28 |
| P027270 full apo | m4 | 0.50 | 0.15 | **0.57** | 0.575 | -0.005 | 83.68 |
| P027270 helix-swap | m0 | 0.50 | 0.23 | **0.62** | 0.615 | +0.005 | 80.00 |
| P027270 helix-swap | m1 | 0.50 | 0.19 | **0.59** | 0.595 | -0.005 | 79.64 |
| P027270 helix-swap | m2 | 0.50 | 0.18 | **0.59** | 0.590 | +0.000 | 79.51 |
| P027270 helix-swap | m3 | 0.50 | 0.17 | **0.58** | 0.585 | -0.005 | 80.03 |
| P027270 helix-swap | m4 | 0.50 | 0.15 | **0.57** | 0.575 | -0.005 | 80.09 |
| P021970 domain-only | m0 | 0.71 | 0.05 | **0.74** | 0.735 | +0.005 | — |
| P021970 domain-only | m1 | 0.73 | 0.01 | **0.73** | 0.735 | -0.005 | — |
| P021970 domain-only | m2 | 0.70 | 0.05 | **0.73** | 0.725 | +0.005 | — |
| P021970 domain-only | m3 | 0.71 | 0.01 | **0.71** | 0.715 | -0.005 | — |
| P021970 domain-only | m4 | 0.70 | 0.01 | **0.71** | 0.705 | +0.005 | — |

*Domain-only rows (DO) are listed with array pLDDT = —; the rank–interface discordance is evaluated on the 25 array-bearing models and the well-predicted domain-only arm is not part of it. This is the expected output of the official formula `ranking_score = 0.8·ipTM + 0.2·pTM + 0.5·fraction_disordered − 100·has_clash` (single-chain ipTM NaN → pTM + 0.5·fd − 100·has_clash), not an algorithm defect.*


**AF3 official `ranking_score` = 0.8·ipTM + 0.2·pTM + 0.5·fraction_disordered − 100·has_clash; for single-chain jobs `ipTM` is NaN, so `ranking_score = pTM + 0.5 × fraction_disordered − 100 × has_clash`.** Across the 30 models the formula reproduces the summary ranking_score with max |residual| 0.01 (summary rounded to 2 decimals), and all 30 models have has_clash = 0.0 (official global criterion: a chain exceeds 50% of its residues or 100 clashing atoms; the direct local scan — 0 non-bonded heavy-atom pairs <2.0 Å, minimum 2.08–2.53 Å — is reported in §3.7). The disorder term contributes up to 0.23 points: array-shuffle **m0–m2** have fraction_disordered **0.43–0.46** and ranking_score **0.62–0.63**, which is **higher than every P021970 full-apo model (0.54–0.56) and every P027270 full-apo model (0.57–0.61)** — and **m0 (0.63) is also higher than every P027270 helix-swap model (0.57–0.62)** — even though their array pLDDT is **46.5–47.3** versus 73.8–75.7 (P021970 full apo), 82.6–83.7 (P027270 full apo) and 79.5–80.1 (P027270 helix-swap). This inversion is the expected rank–interface-metric discordance of the official formula (the 0.5 × fraction_disordered term), not an algorithm defect. The same condition has a bimodal fraction_disordered: m0–m2 0.43–0.46 vs m3–m4 0.23/0.18 (ranking 0.52/0.49). Across the 30 models the Pearson correlation of ranking_score with fraction_disordered is **−0.47**, because the well-folded domain-only arm sits at low disorder and high rank (fd 0.01–0.05; ranking 0.71–0.74; pTM 0.70–0.73; pLDDT 81.2–82.1) — it is not part of the inversion; among the 25 array-bearing models ranking_score correlates −0.02 with array pLDDT. The raw ranking is a composite score whose disorder term rewards disordered models; it is not a fold-validity measure. Condition means: ranking **0.724 (P021970 domain-only) > 0.590 (P027270 helix-swap) ≈ 0.586 (P027270 full apo) > 0.576 (array-shuffle) > 0.552 (P021970 full apo) > 0.526 (P021970 helix-swap)**, while mean array pLDDT is **83.3 (P027270 full) > 79.9 (P027270 helix-swap) > 75.6 (P021970 helix-swap) > 74.7 (P021970 full apo) > 47.1 (array-shuffle)** (domain-only has no array). **Use region pLDDT and block PAE, not the raw ranking_score, when comparing single-chain models with different disorder content.**

*(Figure 3 — `figures/fig3_ranking_score_disorder_trap.png`.)*

### 3.7 Clash audit and structural geometry

**Table 9. Clash audit summary (30 models; source: `results/verified_numbers.json → clash_audit`).**

| Item | Value |
| --- | --- |
| `has_clash = 0.0` (official global criterion: a chain exceeds 50% of its residues or 100 clashing atoms) | 30/30 models |
| Non-bonded heavy-atom pairs <2.0 Å (|sequence index difference| ≥ 2) | 0 pairs (0 models) |
| Minimum non-bonded heavy-atom distance (Å) | 2.08–2.53 |
| Array–domain Cα contacts <8 Å | 0–3 (P021970 full apo); 0 (all other conditions) |


`has_clash = 0.0` in **30/30 models** — the flag is set only when a chain exceeds the official global clash threshold (more than 50% of its residues or more than 100 atoms involved in clashes), so 0.0 by itself does not certify clash-free coordinates; a direct local scan confirms the flag here: **0 non-bonded heavy-atom pairs <2.0 Å** (|sequence index difference| ≥ 2; minimum distance **2.08–2.53 Å**). This contrasts with Conjecture #202 (has_clash 0.0 in 35/35 yet 29/35 models had heavy-atom contacts <2.0 Å; minimum 0.59 Å). The array radius of gyration and maximum Cα span trace the ladder: P021970 full apo 53.3–59.4 Å / 181–205 Å; P021970 helix-swap 47.4–59.8 Å / 159–197 Å; P021970 array-shuffle 35.0–42.0 Å / 119–145 Å; P027270 full apo 39.8–40.9 Å / 122–128 Å; P027270 helix-swap 40.4–43.1 Å / 134–147 Å. The P021970 full-apo array has 250–257 within-array Cα contacts <8 Å (|i−j| ≥ 4) versus 265–300 in array-shuffle, reflecting the lower array prediction confidence. No model predicts the domain packed onto the array (Cα contacts <8 Å: 0–3 in P021970 full apo, 0 in the other five conditions; array–domain PAE 29.4–31.5 Å).

### 3.8 What AF3 does not test

The conjecture's target-binding claim cannot be tested with public data. The 16–18 nt upstream target sequence, the 408 confirmed editing sites, the 129 additional sites, the 62.7-kb mitogenome (SRR38145046), the relatives' MAG proteins (421 proteins / 815 sites) and the 116 / 1,025 protein lists are not public (Phase-1 report §3.5). We did **not** construct a target RNA or dsDNA, a shifted-site control, or a recognition-code model; any AF3 job with such targets would be fabricated input. The 6 conditions here test only the **structural plausibility** of the array and the domain.


## 4. Phase 3 — independent sequence-axis rounds 1–4 (2026-12-28) and closure of the sequence axis

In parallel with the AF3 structural audit, a sequence-only analysis of the same #93 repeat family was carried out on 2026-12-28 in four rounds (rounds 1–3 on the two original representatives P021970 and P027270; round 4 on newly extracted EukProt v3 EP01124 homologs), each round cross-checked by an independent re-implementation (the §4.4 values matched 100% between two independent re-checks). The extraction report is `research/conjecture-93/phase3-homologs-2026-12-28.md`; its two machine-readable outputs are packaged as `data/phase3/phase3_extra_homologs_repeats.fasta` (124 gene-representative records) and `data/phase3/phase3_extra_homologs_metadata.tsv` (175 ORF rows, 35 columns). These analyses test a sequence-side hypothesis not addressed by AF3: whether naturally adjacent 15-aa repeat units are more similar to each other (lag-1) than random unit orders would predict — a signature of order constraint or local tandem duplication.

### 4.1 Rounds 1–2 — adjacent-repeat similarity permutation tests (P021970 and P027270)

Statistic: the sum of exact positional matches between adjacent 15-aa units in the native order (lag-1); the null randomises the unit order while keeping the unit multiset and composition fixed (100,000 permutations for P021970; for P027270 an exact dynamic-programming test over all 13! = 6,227,020,800 orders).

**Table 10. Adjacent-repeat exact-identity permutation tests (rounds 1–2).**

| Protein (units) | Native adjacent exact matches | Random expectation | Excess | Existing Helix Swap | Helix Swap percentile of random | One-sided p | Both ends fixed p |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| P021970 (20 × 15-aa) | 76 | 66.41 | +14.4% | 61 | lower 18.89% | 0.05388 | 0.17214 |
| P027270 (13 × 15-aa) | 58 | 42.62 | +36.1% | 39 | lower 25.64% | 0.000971 | 0.003556 |

P021970: native 76 vs random expectation 66.41 (+14.4%); existing Helix Swap 61 (18.89th percentile of the random distribution); one-sided p = 0.05388 (both-ends-fixed p = 0.17214) — **not significant**. P027270: native 58 vs random expectation 42.62 (+36.1%); existing Helix Swap 39 (25.64th percentile); exact permutation test over all 13! = 6,227,020,800 orders gives one-sided p = 0.000971.

**Table 11. P027270 exact permutation test — sensitivity conditions (round 2).**

| Condition | Exact one-sided p | Multiplicity note |
| --- | ---: | --- |
| Whole array | 0.000971 | Bonferroni 8 tests 0.00777; 56 tests ≈ 0.0544 |
| Both ends fixed | 0.003556 | Bonferroni 8 tests 0.02845 |
| First 2 units fixed | 0.019111 | — |
| First 3 units fixed | 0.035606 | — |
| First 2 units removed | 0.043717 | — |
| First 3 units removed | 0.052159 | — |
| First 4 units removed | 0.050072 | — |

The sensitivity series (whole array 0.000971; both ends fixed 0.003556; first 2 fixed 0.019111; first 3 fixed 0.035606; first 2 removed 0.043717; first 3 removed 0.052159; first 4 removed 0.050072) shows that the P027270 signal is concentrated toward the N-terminal units; after Bonferroni correction over 8 tests the whole-array value is 0.00777 and both-ends-fixed 0.02845, and over all 56 tests the whole-array value is about 0.0544. The P027270 result is therefore kept as **exploratory** and a confirmatory claim is withheld. The existing Helix Swap control (39 vs expectation 42.62) lies in the lower 25.64% of random orders — a below-average perturbation, not an extreme one.

### 4.2 Round 3 — Lag-1 − Lag-2 decay statistic D, terminal-position decomposition, and Phase-1 selection bias

The decay statistic is D = mean lag-1 exact matches − mean lag-2 exact matches. P027270: D = +0.833 (Lag-1 4.833, Lag-2 4.000), exact permutation over all 13! orders; **all 9 conditions p > 0.05** (full-length p = 0.07828; first 3 units removed p = 0.28296; first 4 units removed p = 0.34691). P021970: D = −0.111 (Lag-1 4.000 − Lag-2 4.111), p = 0.60559. The apparent lag-1→lag-2 decay of P027270 observed in round 2 is therefore not statistically established.

**Table 12. Round 3 — Lag-1 − Lag-2 decay statistic D and terminal-position score decomposition.**

| Item | P021970 (20 units) | P027270 (13 units) |
| --- | ---: | ---: |
| Lag-1 mean exact matches | 4.000 | 4.833 |
| Lag-2 mean exact matches | 4.111 | 4.000 |
| Decay D = Lag-1 − Lag-2 | −0.111 | +0.833 |
| p (D) | 0.60559 | 0.07828 (full array; all 9 conditions p > 0.05; first 3 removed 0.28296; first 4 removed 0.34691) |
| Terminal-position contribution to excess | 43.29% | +2.930 of +15.385 (19.05%) |
| — N-terminus / C-terminus | — | +3.510 / −0.580 |
| Residual arrangement effect | — | +12.455 (80.95%) |

**Mathematical score decomposition (not a causal contribution rate):** P027270 excess similarity +15.385 = terminal-position contribution +2.930 (19.05%) [N-terminus +3.510, C-terminus −0.580] + residual arrangement effect +12.455 (80.95%); P021970 terminal contribution 43.29%. Terminal heterogeneity alone therefore does not explain the P027270 excess (about one-fifth), but the remaining 81% is not evidence for structural selection either.

**Phase-1 selection bias.** The Phase-1 candidate criterion — a 45-aa sliding window with mean lag-15 BLOSUM62 ≥ 0.5 for ≥5 consecutive windows — is itself built on adjacent (lag-15) sequence similarity. Testing adjacent similarity within candidates selected for high adjacent similarity induces selection bias (rounds 1–3 are subject to it retrospectively). The conditional permutation p values are therefore **not** generalised as independent evolutionary significance of the family as a whole; they are conditional on the fixed sequence and the selection route.

### 4.3 Round 4 — independent replication in new *A. intermedia* EP01124 homologs

New homolog extraction (`research/conjecture-93/phase3-homologs-2026-12-28.md`): EukProt v3 EP01124, excluding P021970, P027270 and P027270's three same-gene isoforms; **175 ORFs / 124 Trinity genes** (one representative ORF per gene); fixed boundary rule R (45-aa sliding-window lag-15 BLOSUM62 periodicity run + phase scan + 15-aa grid; reproduces the two representatives' Phase-1 unit boundaries exactly); **primary cohort N ≥ 10 = 33 genes** (routes: P1+DOM 19, DOM 14), secondary 5–9 = 83 genes, below5 <5 = 8 genes. The pre-specified analysis: first two repeat units removed; D = Lag-1 − Lag-2 as the single primary statistic; gene-level equal weight; 100,000 permutations; seed **930301**; α = 0.05; boundaries fixed.

**Table 13. Round 4 — independent replication in new EP01124 homologs (seed 930301; 100,000 permutations; first two repeat units removed).**

| Cohort (genes) | Lag-1 | Lag-2 | D = Lag-1 − Lag-2 | D-positive genes | One-sided p | α = 0.05 |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| Primary 33 | 5.0051 | 4.8439 | +0.1613 | 21/33 | 0.10278 | not significant |
| DOM 14 | 5.0638 | 4.8873 | +0.1764 | 9/14 | 0.17966 | not significant |

Both cohorts point in the hypothesised direction but neither reaches significance. **Important caveats:** (i) the DOM route selected candidates by domain homology (phmmer E ≤ 1e-3), but the array-boundary extraction rule R still uses lag-15 BLOSUM62, so DOM is **not a fully independent confirmatory sample**; (ii) a difference in the representative-ORF tie-breaking rule between the pre-specified plan and the delivered file can change 6 genes, of which 2 change DOM classification; the delivered 33-gene / DOM 14 set was kept unchanged. The internal adjacent-similarity increase is therefore **not statistically replicated** at the family level.

### 4.4 Round 4 follow-up — starts_M = 1 complete-N-terminus subset (mutual independent re-check, 100% match)

The primary 33 showed first-unit heterogeneity: unit-1 mean mismatch > internal mean mismatch in 31/33 (93.9%); unit-1 median 14.143 vs internal median 10.255, difference +3.464. Because 17 of the 33 are 5′-partial (no start Met), the 16 genes with an actual start Met (`starts_M = 1`: complete 6 + 3prime_partial 10) were analysed separately; two independent re-implementations agreed on every value (100%).

**Table 14. Round 4 follow-up — first-unit heterogeneity in the starts_M = 1 subset (n = 16 genes).**

| Quantity (median, 15 positions) | Unit 1 | Unit 2 | Internal units |
| --- | ---: | ---: | ---: |
| Mean mismatch per gene — starts_M = 1 (n = 16) | 14.00 | — | 10.59 (difference +3.47; unit 1 > internal 16/16 = 100%) |
| Mean mismatch per gene — starts_M = 0 (n = 17) | 14.14 | — | 10.25 (15/17) |
| Internal consensus match count (out of 15) | 1.00 (6/16 have 0/15) | 3.00 | 7.94 |
| Consensus match count, Leave-One-Out self-reference removed | 1.00 | — | 6.34 (unit 1 < internal 14/16) |
| Cross-gene mean exact match | 0.975 | 1.492 | 3.342 |
| Composition-preserving random expectation | 0.883 | 1.048 | 1.313 |

- Primary 33: unit-1 mean mismatch > internal mean mismatch in 31/33 (93.9%); median 14.143 vs 10.255 (difference +3.464).
- starts_M = 1 (16 genes: complete 6 + 3prime_partial 10): unit-1 mismatch > internal in **16/16 (100%)**; median 14.00 vs 10.59 (difference +3.47). starts_M = 0 (17 genes): 14.14 vs 10.25, 15/17.
- Internal consensus match count (out of 15 positions, median): unit 1 = **1.00** (6/16 have 0/15), unit 2 = **3.00**, internal = **7.94**; with Leave-One-Out self-reference removed, internal = **6.34** (unit 1 < internal in 14/16).
- Cross-gene mean exact match vs composition-preserving random expectation: unit 1 **0.975** vs **0.883** (all gene pairs with ≥5 matching positions occur only among the three YY-repeat-start genes **P001373, P029416, P007808**); unit 2 **1.492** vs **1.048**; internal **3.342** vs **1.313**.
- Array start coordinates: of the 16 starts_M = 1 genes, only **P023380** starts its array at the ORF start (0); the other 15 start 3–96 residues downstream of the ORF start.

**Closure conclusion (verbatim, original Korean):**

> "신규 33개 유전자에서 내부 반복단위의 인접 유사성 증가는 통계적으로 재현되지 않았다. 첫 반복단위의 높은 이질성은 시작 메티오닌을 보유한 표본에서도 유지되었으나, 유전자 간 서열 보존성이 낮았으며 경계 추출 과정에서 비반복 선행 서열이 혼입되었을 가능성이 높다. 현재 자료는 보존된 공통 말단 캡 반복 가설을 지지하지 않는다. 독립적인 구조 정보가 확보될 때까지 서열 분석 축을 종결한다."

*English working translation:* "In the 33 new genes, an increase in adjacent similarity of internal repeat units was not statistically replicated. The high heterogeneity of the first repeat unit persisted even in samples with a start methionine, but cross-gene sequence conservation was low, and non-repeat leader sequence was likely mixed in during boundary extraction. The present data do not support a conserved common terminal-cap repeat hypothesis. The sequence-analysis axis is closed until independent structural information becomes available."

### 4.5 Verdict on the sequence axis

The sequence axis is therefore closed: (i) rounds 1–3 produced only a conditional, selection-biased and multiply-tested exploratory signal in P027270 (exact p = 0.000971 for the whole array, but decay D not significant in any of 9 conditions and ≈ 0.0544 after 56-test Bonferroni); (ii) the pre-specified independent replication in 33 new EP01124 homologs did not reach significance (Primary p = 0.10278; DOM 14 p = 0.17966, with DOM still boundary-dependent on lag-15 BLOSUM62 and 6 genes / 2 DOM labile to the ORF tie rule); (iii) the first-unit heterogeneity (31/33 = 93.9%; starts_M = 1 16/16 = 100%) is better explained by mixing of non-repeat leader sequence through boundary rule R than by a conserved common capping repeat, because cross-gene unit-1 conservation is near the composition-preserving random expectation (0.975 vs 0.883) and consensus match is 1.00/15 (LOO internal 6.34/15) while only P023380 starts its array at the ORF start (the other 15 start 3–96 residues downstream). The Conjecture #93 sequence axis is closed pending independent structural information; this does not bear on the conjecture's untested target-binding claim.

## 5. Discussion — what AF3 supports and what it does not

**1. Supported — a sequence-order-sensitive 15-aa helical array (2/2 homologs, exploratory; single seed each).** The P021970 array is predicted with moderate confidence (array pLDDT 73.78–75.66) and its prediction confidence drops markedly when its residues are shuffled with identical composition (46.49–47.86; exploratory descriptive separation 5/5). Reordering the 20 intact 15-aa units leaves local helical prediction confidence unchanged (75.30–75.81; not separated) but raises the array–array PAE by 5.4 Å (21.9–22.4 → 27.3–27.9 Å; exploratory descriptive separation 5/5) and lowers linker pLDDT: array order affects AF3's relative-placement prediction confidence. The independent homolog P027270 shows a much stronger array self-alignment (array pLDDT 82.63–83.68; PAE array–array 12.70 Å in all 5 sampled models), and its helix-swap control **shows the same PAE order effect (12.70 → 21.30–21.50 Å, +8.6–8.8 Å, exploratory descriptive separation 5/5)** while keeping array pLDDT high (79.51–80.09).

**2. Supported — an independently folded WYR nuclease-like domain; the array/linker is associated with higher domain prediction confidence.** The 172/173-aa domain is predicted with high confidence in P021970 (domain pLDDT 85.88–87.31; median 89.28–90.59; domain–domain PAE 3.00–3.30 Å) and in P027270 (full apo 81.71–82.18, median 88.43–88.63, PAE 4.00 Å; helix-swap 82.61–83.28, median 89.00–89.53, PAE 3.40–3.50 Å). Its prediction confidence is robust to array shuffling (79.92–81.44), though the shuffle lowers it by ~5.9 points. The **domain-only construct (residues 336–507, 172 aa)** is predicted with high confidence on its own (pTM 0.70–0.73; domain pLDDT 81.19–82.08), but its pLDDT is **5.2 points below the full-length domain** and its domain–domain PAE is **7.50–8.40 Å versus 3.00–3.30 Å** (both exploratory descriptive separation 5/5), statistically at the array-shuffle-domain level (not separated). So the original repeat array + linker is associated with ~+5 pLDDT higher domain prediction confidence and ~5 Å tighter domain–domain PAE, even though the domain is not predicted to pack onto it.

**3. Not supported — a rigid 20-helix solenoid and a packed domain–array complex.** Even in the full-apo arm the array–array PAE median is 21.9–22.4 Å and pTM is 0.41–0.43 (below the 0.5 fold guide); array–domain PAE is 30.8–31.3 Å with 0–3 Cα contacts <8 Å (0 in 3/5 models; closest Cα 7.3–11.7 Å). The domain is a separate module connected only through the 34-aa linker; AF3 does not place it on the array in any of the 30 models. Whether the native protein would place the domain on the array under target binding remains open (untested).

**4. Not tested — target binding, RNA vs dsDNA, shifted-site and recognition code.** No target sequence is public. No binding, affinity, editing or catalysis claims are made.

**5. The `ranking_score` disorder-term discordance (official formula, not an algorithm defect).** The official single-chain score is 0.8·ipTM + 0.2·pTM + 0.5·fraction_disordered − 100·has_clash (ipTM is NaN for single chains, so pTM + 0.5·fraction_disordered − 100·has_clash); the 0.5 × fraction_disordered term is therefore expected to reward disordered models. In our 30 models the three low-confidence array-shuffle models m0–m2 (ranking 0.62–0.63; array pLDDT 46.5–47.3) outrank all five P021970 full-apo models (0.54–0.56) and all five P027270 full-apo models (0.57–0.61; array pLDDT 82.6–83.7), and m0 (0.63) also outranks all five P027270 helix-swap models (0.57–0.62; array pLDDT 79.5–80.1); only the well-predicted domain-only arm (ranking 0.71–0.74) is above them. This rank–interface-metric discordance is the expected output of the official formula and is not specific to #93: any disorder-heavy comparison must report region pLDDT and block PAE instead of the raw ranking_score.

**6. What would advance the claim.** (i) Public release of the 408 editing sites, the 62.7-kb mitogenome and the recognition-code model; (ii) AF3 jobs with the 16–18 nt target RNA and dsDNA versus a 2–3 nt shifted control (not possible without i); (iii) multiple seeds per condition and additional homologs (the helix-swap PAE effect is seen in 2/2 homologs, single seed each); (iv) a domain-only construct of P027270 and linker-truncation constructs to dissect the association between the array/linker and domain prediction confidence; (v) biochemical binding and editing assays (AF3 gives neither affinity nor catalysis); (vi) independent structural information for the sequence axis (now closed, §4.5).

**7. Sequence axis closed (new §4).** The independent 2026-12-28 sequence-axis rounds 1–4 (P021970/P027270 permutation tests, decay statistic D, score decomposition, Phase-1 selection-bias audit and an independent replication in 33 new EP01124 homologs) did not replicate a family-wide adjacent-repeat similarity increase (Primary 33 p = 0.10278; DOM 14 p = 0.17966) and do not support a conserved common N-terminal capping repeat; the sequence axis is closed pending independent structural information. The AF3 structural audit and the sequence-axis closure are independent lines: neither establishes the conjecture\'s untested target-binding claim.

## 6. Limitations and honest scope

1. **No wet-lab data.** AF3 confidence metrics are not affinities; no binding, editing, cleavage or catalysis was tested.  
2. **Two proteins (P021970, P027270) plus a domain-only construct, one seed per condition (effective n = 1 per condition).** The 5 models per condition are five diffusion samples sharing one seed (93001–93005, 93007), not independent seeds or biological replicates; condition and seed effects are not separable, and every 5/5-type statement is an exploratory descriptive separation. Exact permutation probabilities (2/252) apply only to the 5 vs 5 comparison under exchangeability and only when the ranges do not overlap.  
3. **Target sequences unavailable.** The 16–18 nt upstream target, the 408 editing sites, the 129 additional sites and the 62.7-kb mitogenome are not public; no RNA vs dsDNA, shifted-site or recognition-code test was possible, and no targets were fabricated.  
4. **P021970 array prediction confidence is moderate.** Even in full apo the array–array PAE median is 21.9–22.4 Å and pTM is 0.41–0.43: a fixed, rigid 20-helix solenoid is not established; the domain is not predicted to pack onto the array (array–domain PAE 30.8–31.3 Å; Cα contacts 0–3). Only the independent homolog P027270 reaches a strong array self-alignment (full apo PAE 12.70 Å; its helix-swap control rises to 21.3–21.5 Å). The isolated domain is predicted with high confidence (pTM 0.70–0.73) but with lower pLDDT and looser domain–domain PAE than in the full-length context; whether the +5.2 pLDDT is associated with the array or the linker alone was not dissected.  
5. **Region blocks are 1-based inclusive** (P021970 array 1–300 / linker 301–334 / domain 335–507; P027270 array 3–198 / linker 199–235 / domain 236–427; P021970 domain-only block 1–172 = residues 336–507). The sequence-defined units span 2–301 (P021970) and 3–197 (P027270); the one-residue boundary difference changes array pLDDT means by ≤0.15 and no conclusion.  
6. **EukProt `EP01124` is a single-run Trinity assembly** (SRR5396453) with isoforms/fragments (406 motif2 proteins = 247 Trinity genes). P021970 is identical to the independent Ribeiro 2020 ORF `Contig_6905` (100%), which cross-validates the sequence; P027270 has no independent assembly cross-check recorded here.  
7. **Phase-1 recheck nuances.** The independent motif2 expectation from pooled composition is 50.52 sites (8.08×) vs the Phase-1 report\'s 50.7 (8.0×). The Phase-1 statement that non-zero BLOSUM62 phases were ≤ +1.7 is corrected: phases +3.21 (offset 4) and +2.21 (offset 5) are also positive; the dominant phase (+4.21) and the shuffle control (−0.51) confirm 15-aa periodicity.  
8. **ranking_score uses the official AF3 formula** (0.8·ipTM + 0.2·pTM + 0.5·fraction_disordered − 100·has_clash; single-chain ipTM NaN → pTM + 0.5·fraction_disordered − 100·has_clash, `confidences.py`); summary values are rounded to 2 decimals (max |residual| 0.01). `has_clash = 0.0` refers to the official global clash threshold (>50% of chain residues or >100 atoms); the local scan found 0 non-bonded heavy-atom pairs <2.0 Å.  
9. **Prior-audit 0 teams is scoped** to the public indexes searched on 2026-12-28 (DataCite, GitHub repositories/issues, Europe PMC, OpenAlex, Crossref, two leaderboards, web; Zenodo API returned HTTP 403 and was replaced by DataCite); it is not a priority claim.  
10. **AF3 raw outputs are not redistributed** (AlphaFold Server Output Terms of Use); only derived numbers in `results/` are included.  
11. **Phase-3 sequence-axis limits (new §4).** Phase-1 candidate selection (45-aa sliding-window lag-15 BLOSUM62 ≥ 0.5 × 5 windows) is tied to the tested similarity (selection bias); the DOM route is still boundary-dependent on lag-15 BLOSUM62 in rule R; 6 genes (2 DOM) change under an alternative representative-ORF tie rule; the three same-gene isoforms of P027270 were excluded; for the original two representatives the Trinity coding DNA was not available, so the dS (synonymous substitution rate) test was not performed and protein sequences were not back-translated; for round 4, `starts_M = 1` has n = 16 genes and cross-gene unit-1 conservation is near the composition-preserving random expectation (0.975 vs 0.883).

## 7. Data and Code Availability

- **Single derived-number file:** `results/verified_numbers.json` — 30-model rows, per-condition ranges/means, 70 pairwise comparisons, the ranking_score decomposition/discordance analysis, clash audit, Phase-1 recheck, helix-window pLDDT and boundary sensitivity.  
- **Tables:** `results/models_30.csv` (30 rows), `results/comparisons.csv`, `results/phase1_recheck.json`, `results/residue_profiles.json`, `results/sha256_manifest.txt`.  
- **Scripts:** `scripts/01_analyze_af3_30models.py` (recomputation; `--af3-root` sets the raw AF3 output path), `scripts/02_make_fig1_periodicity_architecture.py`, `scripts/03_make_fig2_ladder.py`, `scripts/04_make_fig3_ranking_trap.py`, `scripts/04b_make_fig4_domain_only.py`, `scripts/05_write_manuscript_md.py`, `scripts/06_build_ko_pdf.py`, `scripts/07_verify_package.py`, `scripts/README.md`.  
- **Inputs:** `inputs/` — 6 submitted AF3 job-request JSONs (P021970 full apo, helix-swap, array-shuffle, domain-only; P027270 full apo, helix-swap), `CONJ93_representatives.fasta`, `README_inputs.md`.  
- **Figures:** `figures/fig1_periodicity_and_architecture.{png,pdf}`, `figures/fig2_3arm_plddt_and_pae_ladder.{png,pdf}`, `figures/fig3_ranking_score_disorder_trap.{png,pdf}`, `figures/fig4_domain_only_stabilization.{png,pdf}` (300 dpi PNG + vector PDF).  
- **Phase-1 report:** `docs/phase1-audit-2026-12-28.md`.  
- **Phase-3 sequence-axis data (new §4):** `data/phase3/phase3_extra_homologs_repeats.fasta` (124 gene-representative records, 15-aa repeat-array unit concatenation; headers include gene/trin/type/len/array/N/phase/cohort/route/domE/wyr/m1/m2/isoforms) · `data/phase3/phase3_extra_homologs_metadata.tsv` (175 ORF rows, 35 columns: cohort, route, starts_M, boundary rule R coordinates, lag-1/2/3, unit-1/unit-2/internal mean mismatch, domain homology E-value, identity). Source report: `research/conjecture-93/phase3-homologs-2026-12-28.md` (not packaged here).  
- **Terms:** `terms_of_use.md` (AlphaFold Server Output Terms of Use).  
- **Reproduce:** `cd publish/conj93-arcella-repeat-audit && python3 scripts/01_analyze_af3_30models.py && python3 scripts/02_make_fig1_periodicity_architecture.py && python3 scripts/03_make_fig2_ladder.py && python3 scripts/04_make_fig3_ranking_trap.py && python3 scripts/04b_make_fig4_domain_only.py && python3 scripts/05_write_manuscript_md.py && python3 scripts/06_build_ko_pdf.py && python3 scripts/07_verify_package.py`.

## 8. References

1. Anthropic — *Claude Conjectures — Conjecture #93: Helical-repeat proteins of some testate amoebae may mark sites where editing adds adenosines to mitochondrial RNA*, Version 1, 17 Dec 2026, <https://conjectures.claude.com/genome-gazing/93> (status conjecture/Open; content_sha256 `15046e6a66e90ce663ce717923eee8cf71f60970213826a82d094e97558aee7f`).  
2. Abramson, J. et al. — *Accurate structure prediction of biomolecular interactions with AlphaFold 3*, Nature **630**, 493–500 (2024), doi:10.1038/s41586-024-07487-w.  
3. Google DeepMind — *AlphaFold 3* source code, `src/alphafold3/model/confidences.py` (`_IPTM_WEIGHT = 0.8`, `_FRACTION_DISORDERED_WEIGHT = 0.5`, `_CLASH_PENALIZATION_WEIGHT = 100.0`; single-chain `ranking_score = pTM + 0.5 × fraction_disordered − 100 × has_clash`), <https://github.com/google-deepmind/alphafold3>; *AlphaFold Server Output Terms of Use*, <https://alphafoldserver.com/output-terms> (`terms_of_use.md`).  
4. Richter, D., Berney, C., Strassert, J., Poh, Y.-P., Herman, E.K., Muñoz-Gómez, S.A., Wideman, J.G., Burki, F., de Vargas, C. — *EukProt: a database of genome-scale predicted proteins across the diversity of eukaryotes*, PeerJ (2022), doi:10.7717/peerj.14031; EukProt v3 dataset (22 Nov 2021), Figshare doi:10.6084/m9.figshare.12417881.v3 (article 12417881; file `EukProt_proteins.v03.2021_11_22.tgz`; `EP01124_Arcella_intermedia` from SRR5396453 / PRJNA380424).  
5. Ribeiro, G.M., Porfírio-Sousa, A.L., Maurer-Alcalá, X.X., Katz, L.A., Lahr, D.J.G. — *De novo sequencing, assembly, and annotation of the transcriptome for the free-living testate amoeba Arcella intermedia*, J. Eukaryot. Microbiol. **67**(3), 383–392 (2020), doi:10.1111/jeu.12788, PMID 31971327; data repository `GiuliaRibeiro/Denovo_transcriptome_Arcella`.  
6. Gilboda (@gilboda1) — *Claude Conjecture #93 — 유각 아메바의 helical-repeat 단백질이 미토콘드리아 RNA 편집(아데노신 삽입) 부위를 표지한다? · 1단계 정밀 해부 및 AF3 준비*, Phase-1 audit report, 2026-12-28 14:16 KST (packaged as `docs/phase1-audit-2026-12-28.md`).  
7. Gilboda (@gilboda1), Ph.D. — *Independent Computational Auditing of AI-Generated Biological Conjectures: A 13-Preprint Protocol, Failure-Mode Taxonomy, and Corpus*, Version 1.0.0, 2026-12-28, Zenodo, doi:10.5281/zenodo.25705162 (companion methodology preprint; cross-reference only).  
8. NCBI SRA/ENA — SRR5396453 (PRJNA380424), PRJNA515423 (TSA GIBP01), SRR38145046 (mitogenome source; not public as an assembly) — 2026-12-28 snapshot in the Phase-1 report.  
9. Gilboda (@gilboda1) — *#93 제3차 검증용 — Arcella intermedia (EP01124) 추가 15-aa helical-repeat 동종체 전수 추출*, 2026-12-28 21:12 KST (`research/conjecture-93/phase3-homologs-2026-12-28.md`; machine-readable outputs packaged as `data/phase3/phase3_extra_homologs_repeats.fasta` and `data/phase3/phase3_extra_homologs_metadata.tsv`).  

---

## Appendix A — all 30 AF3 models (source: `results/verified_numbers.json → models`)

| Key | Model | Seed | pTM | ranking | frac_disord | arr pLDDT | link pLDDT | dom pLDDT | dom median | PAE arr–arr | PAE dom–dom | PAE arr–dom | Rg arr (Å) | max span (Å) | <2 Å pairs | min non-bonded (Å) |
| --- | :-: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | :-: | ---: |
| **F** | m0 | 93001 | 0.42 | 0.56 | 0.29 | 73.78 | 76.29 | 86.87 | 90.13 | 21.90 | 3.10 | 31.00 | 59.4 | 205.3 | 0 | 2.45 |
| **F** | m1 | 93001 | 0.43 | 0.56 | 0.27 | 75.00 | 76.34 | 87.31 | 90.59 | 22.20 | 3.00 | 30.80 | 55.0 | 186.6 | 0 | 2.40 |
| **F** | m2 | 93001 | 0.42 | 0.55 | 0.27 | 74.03 | 76.88 | 87.16 | 90.50 | 22.40 | 3.00 | 31.00 | 55.3 | 182.0 | 0 | 2.25 |
| **F** | m3 | 93001 | 0.41 | 0.55 | 0.26 | 75.21 | 76.12 | 86.26 | 89.65 | 22.40 | 3.10 | 31.30 | 53.3 | 181.3 | 0 | 2.48 |
| **F** | m4 | 93001 | 0.41 | 0.54 | 0.26 | 75.66 | 76.05 | 85.88 | 89.28 | 22.10 | 3.30 | 31.30 | 56.7 | 185.4 | 0 | 2.30 |
| **H** | m0 | 93002 | 0.42 | 0.53 | 0.23 | 75.62 | 75.15 | 87.24 | 90.52 | 27.30 | 3.00 | 31.50 | 55.3 | 175.5 | 0 | 2.41 |
| **H** | m1 | 93002 | 0.42 | 0.53 | 0.23 | 75.62 | 74.97 | 87.25 | 90.16 | 27.90 | 3.10 | 31.40 | 59.8 | 196.5 | 0 | 2.35 |
| **H** | m2 | 93002 | 0.42 | 0.53 | 0.22 | 75.81 | 75.16 | 87.51 | 90.62 | 27.40 | 3.00 | 31.50 | 47.4 | 158.7 | 0 | 2.42 |
| **H** | m3 | 93002 | 0.42 | 0.52 | 0.20 | 75.30 | 74.78 | 87.00 | 90.22 | 27.40 | 3.10 | 31.50 | 50.7 | 165.4 | 0 | 2.39 |
| **H** | m4 | 93002 | 0.41 | 0.52 | 0.21 | 75.48 | 75.12 | 87.00 | 90.36 | 27.40 | 3.00 | 31.50 | 50.9 | 167.1 | 0 | 2.30 |
| **S** | m0 | 93003 | 0.40 | 0.63 | 0.46 | 46.53 | 67.89 | 81.44 | 85.61 | 30.30 | 3.50 | 31.30 | 40.7 | 134.3 | 0 | 2.53 |
| **S** | m1 | 93003 | 0.41 | 0.62 | 0.44 | 47.20 | 68.75 | 81.34 | 86.04 | 30.20 | 3.50 | 31.10 | 42.0 | 144.8 | 0 | 2.46 |
| **S** | m2 | 93003 | 0.41 | 0.62 | 0.43 | 46.49 | 69.67 | 81.19 | 85.78 | 30.20 | 3.60 | 31.10 | 41.0 | 132.8 | 0 | 2.33 |
| **S** | m3 | 93003 | 0.41 | 0.52 | 0.23 | 47.32 | 68.52 | 80.21 | 84.52 | 29.40 | 3.70 | 31.00 | 35.6 | 126.0 | 0 | 2.08 |
| **S** | m4 | 93003 | 0.40 | 0.49 | 0.18 | 47.86 | 67.42 | 79.92 | 84.17 | 29.30 | 3.80 | 30.90 | 35.0 | 119.0 | 0 | 2.42 |
| **P2** | m0 | 93004 | 0.50 | 0.61 | 0.22 | 82.63 | 80.21 | 82.18 | 88.61 | 12.70 | 4.00 | 29.50 | 40.9 | 127.8 | 0 | 2.34 |
| **P2** | m1 | 93004 | 0.50 | 0.59 | 0.19 | 83.51 | 80.42 | 81.79 | 88.43 | 12.70 | 4.00 | 29.50 | 40.6 | 126.9 | 0 | 2.33 |
| **P2** | m2 | 93004 | 0.50 | 0.58 | 0.17 | 83.54 | 80.04 | 81.99 | 88.63 | 12.70 | 4.00 | 29.40 | 40.5 | 128.0 | 0 | 2.42 |
| **P2** | m3 | 93004 | 0.49 | 0.58 | 0.17 | 83.28 | 80.15 | 81.81 | 88.42 | 12.70 | 4.00 | 29.50 | 40.6 | 126.7 | 0 | 2.33 |
| **P2** | m4 | 93004 | 0.50 | 0.57 | 0.15 | 83.68 | 79.99 | 81.71 | 88.47 | 12.70 | 4.00 | 29.40 | 39.8 | 121.6 | 0 | 2.32 |
| **P2H** | m0 | 93005 | 0.50 | 0.62 | 0.23 | 80.00 | 79.42 | 83.28 | 89.53 | 21.40 | 3.40 | 31.00 | 43.1 | 147.1 | 0 | 2.38 |
| **P2H** | m1 | 93005 | 0.50 | 0.59 | 0.19 | 79.64 | 78.63 | 82.61 | 89.00 | 21.50 | 3.40 | 30.80 | 40.4 | 134.0 | 0 | 2.32 |
| **P2H** | m2 | 93005 | 0.50 | 0.59 | 0.18 | 79.51 | 79.09 | 82.77 | 89.39 | 21.30 | 3.40 | 31.10 | 41.9 | 145.1 | 0 | 2.36 |
| **P2H** | m3 | 93005 | 0.50 | 0.58 | 0.17 | 80.03 | 78.73 | 82.80 | 89.47 | 21.30 | 3.50 | 30.90 | 43.1 | 147.1 | 0 | 2.23 |
| **P2H** | m4 | 93005 | 0.50 | 0.57 | 0.15 | 80.09 | 79.18 | 82.84 | 89.48 | 21.40 | 3.40 | 31.10 | 41.7 | 142.7 | 0 | 2.42 |
| **DO** | m0 | 93007 | 0.71 | 0.74 | 0.05 | — | — | 81.54 | 86.44 | — | 7.90 | — | — | — | 0 | 2.48 |
| **DO** | m1 | 93007 | 0.73 | 0.73 | 0.01 | — | — | 82.08 | 87.07 | — | 7.50 | — | — | — | 0 | 2.41 |
| **DO** | m2 | 93007 | 0.70 | 0.73 | 0.05 | — | — | 81.19 | 86.16 | — | 8.30 | — | — | — | 0 | 2.46 |
| **DO** | m3 | 93007 | 0.71 | 0.71 | 0.01 | — | — | 81.42 | 86.37 | — | 8.00 | — | — | — | 0 | 2.47 |
| **DO** | m4 | 93007 | 0.70 | 0.71 | 0.01 | — | — | 81.20 | 86.20 | — | 8.40 | — | — | — | 0 | 2.44 |

F = P021970 full apo (93001); H = P021970 helix-swap (93002); S = P021970 array-shuffle (93003); P2 = P027270 full apo (93004); P2H = P027270 helix-swap (93005); DO = P021970 domain-only (93007, residues 336–507, 172 aa; no array/linker — array metrics shown as —). All 30 models: chain A = input sequence (507 / 427 / 172 aa), 0 templates directories, 0 `_ma_template` rows, `has_clash = 0.0` (official global clash threshold: >50% of chain residues or >100 atoms). PAE values in Å; pLDDT = mean of per-residue mean all-atom pLDDT.

## Appendix B — claim-by-claim verdict table

| # | Claim tested | This package's test | Result | Verdict |
| --- | --- | --- | --- | --- |
| B1 | EukProt v3 `EP01124` contains the motif2 helical-repeat family | Independent motif2 re-scan (37,366 ORFs) | 406 proteins / 408 sites vs 50.52 expected (8.08×); 119 periodic proteins (Phase-1) | **Supported** |
| B2 | P021970 is a 20 × 15-aa helical-repeat protein with a WYR nuclease-like domain | Sequence architecture recheck | 507 aa; units 2–301 (20 × 15); WYR 336; motif2 432; 100% identical to Ribeiro 2020 Contig_6905[12:507] | **Supported** |
| B3 | The array has 15-aa sequence periodicity | BLOSUM62 lag-15 phase scan + 200 shuffles | Phase 0 +4.21 (P021970), +5.50 (P027270) vs shuffle −0.51 / −0.48 | **Supported** (secondary positive phases noted) |
| B4 | AF3 predicts a foldable P021970 helical array | AF3 F, 5 models (single seed) | Array pLDDT 73.78–75.66; array–array PAE 21.9–22.4 Å (itself high); pTM 0.41–0.43 | **Partially supported — moderate prediction confidence; rigid solenoid not established** |
| B5 | Array order affects AF3 relative-placement prediction confidence | AF3 H vs F and P2H vs P2 (exploratory) | P021970: array pLDDT not separated (75.30–75.81 vs 73.78–75.66); PAE array–array 27.3–27.9 vs 21.9–22.4 Å (exploratory descriptive separation 5/5, +5.4 Å); linker pLDDT lower. P027270: array pLDDT 79.51–80.09 vs 82.63–83.68 (exploratory descriptive separation 5/5, −3.5); **PAE array–array 21.30–21.50 vs 12.70 Å (exploratory descriptive separation 5/5, +8.6–8.8 Å)** | **Supported for relative-placement prediction confidence in 2/2 homologs (single seed each)** |
| B6 | Array prediction confidence depends on residue sequence (composition-matched shuffle) | AF3 S vs F | Array pLDDT 46.49–47.86 vs 73.78–75.66 (exploratory descriptive separation 5/5, −27.7 on means); PAE 29.3–30.3 vs 21.9–22.4 Å | **Supported (lower prediction confidence)** |
| B7 | The WYR domain is predicted as an independent folded domain | Domain pLDDT / domain–domain PAE (all arms, incl. domain-only) | Domain pLDDT 85.88–87.31 (F), 87.00–87.51 (H), 79.92–81.44 (S), 81.71–82.18 (P2), 82.61–83.28 (P2H), 81.19–82.08 (DO); dom–dom PAE 3.0–4.0 Å in full-length arms, 7.50–8.40 Å isolated | **Supported** |
| B8 | The domain packs onto the array | Array–domain PAE and contacts | PAE arr–dom 29.4–31.5 Å; Cα contacts <8 Å 0–3 (F) or 0; min Cα 7.3–11.7 Å | **Not supported** |
| B9 | An independent homolog reproduces the array + domain architecture | AF3 P2 and P2H (P027270 full apo and helix-swap) | P2: array pLDDT 82.63–83.68; PAE array–array 12.70 Å (all 5 sampled models); domain pLDDT 81.71–82.18; array–domain PAE 29.4–29.5 Å. P2H: array pLDDT 79.51–80.09; PAE 21.30–21.50 Å; domain 82.61–83.28 | **Supported — architecture and order effect seen again (exploratory)** |
| B10 | The protein binds 16–18 nt upstream target RNA/DNA | — | Target sequence unavailable; not tested; not fabricated | **Not tested** |
| B11 | Helix units map to 3-nt recognition code | — | Recognition code / editing sites unavailable | **Not tested** |
| B12 | AF3 `ranking_score` ranks the best-predicted model first | ranking_score decomposition, 30 models | Official formula 0.8·ipTM + 0.2·pTM + 0.5·fraction_disordered − 100·has_clash (single-chain ipTM NaN → pTM + 0.5·fd − 100·has_clash); low-confidence S m0–m2 (0.62–0.63; array pLDDT 46.5–47.3) outrank F (0.54–0.56), P2 (0.57–0.61) and P2H (0.57–0.62; S m0 0.63); only the well-predicted DO (0.71–0.74; pTM 0.70–0.73) sits above | **Expected rank–interface-metric discordance under the official formula (not an algorithm defect)** |
| B13 | `has_clash = 0.0` means clash-free coordinates | Non-bonded heavy-atom scan (30 models) | 30/30 has_clash 0.0 under the official global threshold (>50% of chain residues or >100 clashing atoms); local scan: 0 non-bonded pairs <2.0 Å; min 2.08–2.53 Å | **Consistent** |
| B14 | The repeat array/linker is associated with higher WYR-domain prediction confidence | AF3 DO (domain-only) vs F domain block | Isolated: pTM 0.70–0.73, domain pLDDT 81.19–82.08, dom–dom PAE 7.50–8.40 Å; full-length F: 85.88–87.31, 3.00–3.30 Å (exploratory descriptive separation 5/5, −5.2 pLDDT); DO ≈ S domain (not separated) | **Supported — ~+5 pLDDT higher prediction confidence (not a stability or binding measurement)** |
| B15 | P021970 adjacent-repeat similarity is non-random | Rounds 1–2 permutation test (100,000) | 76 vs 66.41 expected (+14.4%); Helix Swap 61 (lower 18.89%); one-sided p = 0.05388; both ends fixed 0.17214 | **Not supported (not significant)** |
| B16 | P027270 adjacent-repeat similarity is non-random | Round 2 exact DP permutation over 13! = 6,227,020,800 orders | 58 vs 42.62 expected (+36.1%); Helix Swap 39 (lower 25.64%); p = 0.000971; sensitivity 0.003556–0.050072; Bonferroni 8 tests 0.00777 (both ends 0.02845), 56 tests ≈ 0.0544 | **Exploratory only — confirmatory claim withheld** |
| B17 | Lag-1 − Lag-2 decay D is significant | Round 3 exact/Monte Carlo permutation | P027270 D = +0.833, all 9 conditions p > 0.05 (full 0.07828; first 3 removed 0.28296; first 4 removed 0.34691); P021970 D = −0.111, p = 0.60559 | **Not supported** |
| B18 | Terminal-position contribution explains the excess | Round 3 mathematical score decomposition (not causal) | P027270 excess +15.385 = terminal +2.930 (19.05%; N +3.510, C −0.580) + residual +12.455 (80.95%); P021970 terminal 43.29% | **Terminal position accounts for a minority (19.05%) in P027270** |
| B19 | Internal adjacent-repeat similarity increase replicates in new EP01124 homologs | Round 4 (175 ORFs / 124 Trinity genes; primary N ≥ 10 = 33 genes; seed 930301; 100,000 permutations; first 2 units removed) | Primary 33: Lag-1 5.0051, Lag-2 4.8439, D = +0.1613, 21/33 positive, p = 0.10278; DOM 14: 5.0638 / 4.8873, D = +0.1764, 9/14 positive, p = 0.17966; DOM boundary rule R still uses lag-15 BLOSUM62; 6 genes (2 DOM) sensitive to ORF tie rule | **Not statistically replicated** |
| B20 | A conserved common N-terminal capping repeat exists | Round 4 follow-up (starts_M = 1, n = 16) | 31/33 (93.9%) unit-1 > internal (14.143 vs 10.255, +3.464); starts_M = 1 16/16 (100%) 14.00 vs 10.59 (+3.47); consensus match unit 1 1.00 / unit 2 3.00 / internal 7.94 (LOO 6.34; 14/16); cross-gene unit 1 0.975 vs composition-preserving random 0.883 (≥5-matching pairs only among P001373, P029416, P007808), unit 2 1.492 vs 1.048, internal 3.342 vs 1.313; only P023380 starts its array at ORF start 0 (others 3–96 aa downstream) | **Not supported — boundary-extraction mixing of non-repeat leader likely; sequence axis closed** |


## Appendix C — glossary

- **F / H / S / P2 / P2H / DO** — P021970 full apo (seed 93001), P021970 helix-unit swap (93002), P021970 array residue shuffle (93003), P027270 full apo (93004), P027270 helix-unit swap (93005), P021970 domain-only (93007; residues 336–507, 172 aa).  
- **pLDDT** — per-residue confidence (0–100); here the mean over atoms of a residue and then over residues of a region; median also given.  
- **PAE** — Predicted Aligned Error (Å); block median over all pairs in a region (diagonal included) or over array rows × domain columns for array–domain.  
- **fraction_disordered** — fraction of protein residues with relative solvent accessibility above the AF3 disorder threshold.  
- **ranking_score** — official AF3 formula 0.8·ipTM + 0.2·pTM + 0.5·fraction_disordered − 100·has_clash; single-chain ipTM is NaN, giving pTM + 0.5·fraction_disordered − 100·has_clash (not a validity or affinity score).  
- **has_clash** — AF3 global clash flag, set when a chain exceeds 50% of its residues or 100 atoms involved in clashes (not a per-atom overlap test).  
- **Exploratory descriptive separation (5/5)** — all five sampled models of one condition lie on one side of all five of another; because the 5 models share one seed (effective n = 1/condition), this is a descriptive range statement, not independent replication.  
- **useStructureTemplate: false** — inference-time structural-template blocking only; MSA construction and learned model memory are retained.  
- **Blocks** — 1-based inclusive regions: P021970 array 1–300 / linker 301–334 / domain 335–507; P027270 array 3–198 / linker 199–235 / domain 236–427; P021970 domain-only 1–172 (= P021970 336–507).  
- **Sequence-defined units** — P021970 20 × 15-aa units at residues 2–301; P027270 13 × 15-aa units at residues 3–197.  
- **Phase-3 terms (new §4)** — lag-k exact match: mean number of identical positions between unit i and unit i+k over 15; D = Lag-1 − Lag-2; 13! = 6,227,020,800 exact DP permutation test; rule R: fixed boundary rule (45-aa sliding-window lag-15 BLOSUM62 ≥ 0.5 for ≥5 consecutive windows → phase scan → 15-aa grid); primary cohort N ≥ 10; DOM route (phmmer E ≤ 1e-3); starts_M = 1 (ORF starts with Met); LOO = Leave-One-Out internal consensus; cross-gene mean exact match.  
- **[unavailable]** — values not obtainable from public sources (16–18 nt targets, 408 sites, 62.7-kb mitogenome).


---

*업데이트: 2026-12-28 22:00 KST · v1.1.0 (local major revision; v1.0.0 published record and DOI 10.5281/zenodo.25709392 unchanged; no v1.1.0 Release or Zenodo record) · Gilboda (@gilboda1), Ph.D. · ORCID 0009-0007-7658-6561 · AF3 numbers recomputed by `scripts/01_analyze_af3_30models.py` into `results/verified_numbers.json`; Phase-3 numbers from the 2026-12-28 rounds 1–4 (§4).*

