# NOTICE — attribution, AF3 terms, prior-work respect and licence scope

**Version 1.1.0 (local major revision; published record v1.0.0) · 업데이트: 2026-12-28 22:00 KST**

> **Status note.** This is a **public preprint package** — GitHub [jacobach5025-blip/conj93-arcella-repeat-audit](https://github.com/jacobach5025-blip/conj93-arcella-repeat-audit) (Release [`v1.0.0`](https://github.com/jacobach5025-blip/conj93-arcella-repeat-audit/releases/tag/v1.0.0), id 500508616; tag → `f59b737`) · Zenodo record [25709392](https://zenodo.org/records/25709392) (v1.0.0 Version DOI [10.5281/zenodo.25709392](https://doi.org/10.5281/zenodo.25709392); Concept DOI [10.5281/zenodo.25709391](https://doi.org/10.5281/zenodo.25709391)). **Six** AlphaFold Server single-chain jobs were executed by the author (each 5 models, 30 models in total): `AF3_93_P021970_full_apo` (seed **93001**), `AF3_93_P021970_helixswap` (seed **93002**), `AF3_93_P021970_arrayshuffle` (seed **93003**), `AF3_93_P027270_full_apo` (seed **93004**), `AF3_93_P027270_helixswap` (seed **93005**) and `AF3_93_P021970_domain_only` (seed **93007**), all `useStructureTemplate: false` (inference-time template blocking only; MSA and learned model memory retained; one seed per condition → 5 diffusion samples per condition, effective n = 1 per condition).
>
> **v1.1.0 local major revision (2026-12-28 22:00 KST; not pushed; v1.0.0 Release and existing DOI 10.5281/zenodo.25709392 unchanged; no v1.1.0 Release or Zenodo record).** Adds §4 — Phase-3 independent sequence-axis rounds 1–4 (2026-12-28) and closure of the sequence axis — together with the two machine-readable Phase-3 files now packaged under `data/phase3/` (`phase3_extra_homologs_repeats.fasta`, 124 gene-representative records; `phase3_extra_homologs_metadata.tsv`, 175 ORF rows × 35 columns). Applies the Major Revision terminology/statistics corrections: single-seed pseudo-replication (5 diffusion samples per condition = effective n = 1 per condition; condition and seed effects not separable) stated first; 5/5-type separations demoted to exploratory descriptive separation; stabilisation/collapse/binding wording replaced by prediction-confidence increase/decrease; P021970 full-apo array–array PAE 21.9–22.4 Å stated as itself high; `ranking_score` inversion framed as an expected rank–interface-metric discordance under the official formula `0.8·ipTM + 0.2·pTM + 0.5·fraction_disordered − 100·has_clash` (not an algorithm defect); `has_clash = 0.0` framed against the official global clash threshold (>50% of chain residues or >100 clashing atoms); `useStructureTemplate: false` clarified as inference-time template blocking only. **AF3 30-model numbers (`results/*.csv`, `results/*.json`) and figures are unchanged.**

## 1. Scope

This package is the record of a computational preprint prepared on 2026-12-28 (KST) that independently audits Claude Conjecture #93 (helical-repeat proteins of some testate amoebae may mark sites where editing adds adenosines to mitochondrial RNA). It contains no new wet-lab data and has not been peer reviewed. **Author:** Gilboda (@gilboda1), Ph.D. · **ORCID:** [0009-0007-7658-6561](https://orcid.org/0009-0007-7658-6561). **Status:** public preprint record v1.0.0 — GitHub Release v1.0.0 (id 500508616) · Zenodo record 25709392 (Version DOI [10.5281/zenodo.25709392](https://doi.org/10.5281/zenodo.25709392); Concept DOI [10.5281/zenodo.25709391](https://doi.org/10.5281/zenodo.25709391)); **v1.1.0 local major revision (not pushed, not deposited)**.

## 2. AI collaboration notice

The analysis scripts, figures, manuscript text and this notice were prepared by Gilboda (@gilboda1), Ph.D., working with an AI research assistant (Claude-based agent, Anthropic) in the Gilboda one-person laboratory as a computational and editorial aid. All quantitative statements are traceable to the scripts in `scripts/` and the JSON in `results/` (and, for Phase-3, to the packaged `data/phase3/` files and the source report `research/conjecture-93/phase3-homologs-2026-12-28.md`, 2026-12-28 21:12 KST) and can be recomputed from public data and the local raw AF3 outputs. The author is responsible for all scientific claims, interpretations and errors. AI tools were not authors and are not listed as such.

## 3. Prior independent work — respect and citation

Conjecture #93 was searched in public indexes on 2026-12-28 (13:59–14:16 KST; DataCite covering Zenodo DOIs, GitHub repositories and issues, Europe PMC, OpenAlex, Crossref, two community leaderboards, web search; Zenodo's own API returned HTTP 403 and was replaced by DataCite): **no prior independent audit was found (0 teams)** within those indexes. This is a scoped index statement, not a priority claim. We explicitly acknowledge:

- **Anthropic** — *Claude Conjectures — Conjecture #93: Helical-repeat proteins of some testate amoebae may mark sites where editing adds adenosines to mitochondrial RNA*, Version 1, 17 Dec 2026, <https://conjectures.claude.com/genome-gazing/93> (status conjecture/Open; content_sha256 15046e6a…ee7f).
- **Richter, D. et al.** — *EukProt: a database of genome-scale predicted proteins across the diversity of eukaryotes*, PeerJ (2022), doi:10.7717/peerj.14031; EukProt v3 dataset (22 Nov 2021), Figshare doi:10.6084/m9.figshare.12417881.v3 (`EP01124_Arcella_intermedia`, SRR5396453 / PRJNA380424).
- **Ribeiro, G.M., Porfírio-Sousa, A.L., Maurer-Alcalá, X.X., Katz, L.A. & Lahr, D.J.G.** — *De novo sequencing, assembly, and annotation of the transcriptome for the free-living testate amoeba Arcella intermedia*, J. Eukaryot. Microbiol. **67**(3), 383–392 (2020), doi:10.1111/jeu.12788, PMID 31971327.
- **Abramson, J. et al.** — *Nature* **630**, 493–500 (2024) — AlphaFold 3; **Google DeepMind** — AlphaFold 3 source code (`src/alphafold3/model/confidences.py`) and AlphaFold Server Output Terms of Use (`terms_of_use.md`).
- **Phase 1 audit report by the same author** — `docs/phase1-audit-2026-12-28.md` (2026-12-28 14:16 KST).
- **Phase 3 homolog extraction report by the same author (v1.1.0, new §4)** — `research/conjecture-93/phase3-homologs-2026-12-28.md` (2026-12-28 21:12 KST; *Arcella intermedia* EP01124 additional 15-aa helical-repeat homolog extraction), with its two machine-readable outputs packaged as `data/phase3/phase3_extra_homologs_repeats.fasta` and `data/phase3/phase3_extra_homologs_metadata.tsv`. The Phase-3 rounds 1–4 numbers were cross-checked by two independent re-implementations (§4.4 matched 100%); the sequence-axis conclusion is recorded verbatim in §4.4.

Prior-work files were read for comparison only; their content remains under their authors' terms, and nothing from them is relicensed here.

## 4. AlphaFold terms and AF3 status

- **AlphaFold Server output (six completed single-chain jobs, 5 models each, 30 models total; seeds 93001, 93002, 93003, 93004, 93005, 93007).** The summary confidence metrics (pTM, ranking_score, fraction_disordered, has_clash), full-data PAE matrices/medians, pLDDT values, radii of gyration, contacts, distances and clash statistics reported in `MANUSCRIPT.md`, `MANUSCRIPT_KO.pdf`, `results/verified_numbers.json` and `figures/fig1…fig4` are derived from AlphaFold Server output and remain subject to the **AlphaFold Server Output Terms of Use** (`terms_of_use.md`; <https://alphafoldserver.com/output-terms>). Our use is non-commercial academic research with open publication; no commercial use, no automated ligand-docking, no model training. **No AF3 output coordinates (mmCIF), full-data JSON, PAE matrices or MSAs are redistributed.** AF3 reports neither ΔΔG nor binding affinity. AF3 does not prove binding or catalysis: **in vitro binding, RNA editing, cleavage and the recognition code were not tested.** All AF3 values are prediction-confidence metrics; `has_clash = 0.0` refers to the official global clash threshold (>50% of chain residues or >100 clashing atoms) and is reported alongside the direct local scan (0 non-bonded heavy-atom pairs <2.0 Å; minimum 2.08–2.53 Å).
- **What is not claimed:** 16–18 nt upstream target recognition; RNA-versus-dsDNA preference; shifted-site control; 3-nt recognition code; a rigid 20-helix solenoid; domain–array docking; priority; wet-lab activity; conserved common N-terminal capping repeat (not supported; sequence axis closed, §4.5). The target sequence, the 408 confirmed editing sites and the 62.7-kb mitogenome are not public and were not reconstructed or fabricated.

## 5. Licence scope

- Text, scripts, figures, derived numbers, input JSONs and the packaged Phase-3 data (`data/phase3/phase3_extra_homologs_repeats.fasta`, `phase3_extra_homologs_metadata.tsv`; derived from public EukProt v3 EP01124 sequences) are **CC BY 4.0** (`LICENSE`, `LICENSE-DATA`), to the extent they are authored works of the author.
- AF3-derived numbers and figures remain subject to the AlphaFold Server Output Terms of Use; they are not relicensed under CC BY 4.0.
- Prior works (Conjecture #93 page, EukProt, Ribeiro 2020 data, AlphaFold 3) remain under their own terms.

## 6. Contact

Gilboda (@gilboda1), Ph.D. · ORCID 0009-0007-7658-6561

---

**업데이트: 2026-12-28 22:00 KST** · v1.1.0 local major revision · published record v1.0.0 · Version DOI 10.5281/zenodo.25709392 (Concept DOI 10.5281/zenodo.25709391) · Gilboda (@gilboda1), Ph.D. · ORCID 0009-0007-7658-6561
