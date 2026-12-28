# #93 *Arcella intermedia* 15-aa helical-repeat 단백질 P021970 — 독립 컴퓨테이션 프리프린트 패키지: AF3 6조건 × 5모델 = 30모델 (template-free) (v1.0.0 공개 프리프린트; Zenodo Version DOI 10.5281/zenodo.25709392; Concept DOI 10.5281/zenodo.25709391)

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.25709392-brightgreen.svg)](https://doi.org/10.5281/zenodo.25709392)
[![Concept DOI](https://img.shields.io/badge/Concept%20DOI-10.5281%2Fzenodo.25709391-blue.svg)](https://doi.org/10.5281/zenodo.25709391)
[![ORCID](https://img.shields.io/badge/ORCID-0009--0007--7658--6561-A6CE39.svg)](https://orcid.org/0009-0007-7658-6561)

**업데이트: 2026-12-28 16:45 KST** · **Version 1.0.0** · **Resource type: Preprint (computational; not peer reviewed; no wet-lab data)** · **v1.0.0 Version DOI: [10.5281/zenodo.25709392](https://doi.org/10.5281/zenodo.25709392)** · **Concept DOI: [10.5281/zenodo.25709391](https://doi.org/10.5281/zenodo.25709391)** (all versions)
**Author:** Gilboda (@gilboda1), Ph.D. · ORCID [0009-0007-7658-6561](https://orcid.org/0009-0007-7658-6561)
**Status:** 공개 프리프린트 — GitHub [jacobach5025-blip/conj93-arcella-repeat-audit](https://github.com/jacobach5025-blip/conj93-arcella-repeat-audit) · Release [`v1.0.0`](https://github.com/jacobach5025-blip/conj93-arcella-repeat-audit/releases/tag/v1.0.0) (id 500508616) · Zenodo record [25709392](https://zenodo.org/records/25709392) (v1.0.0) · **동반 방법론 프리프린트: [10.5281/zenodo.25705162](https://doi.org/10.5281/zenodo.25705162)**
**Licence:** 문서·스크립트·그림·파생 데이터·입력 JSON CC BY 4.0 (`LICENSE`, `LICENSE-DATA`) · AF3 파생 지표는 AlphaFold Server Output Terms of Use (`terms_of_use.md`) — AF3 원시 출력(mmCIF·full-data·PAE 행렬·MSA)은 재배포하지 않음
**English manuscript:** [`MANUSCRIPT.md`](MANUSCRIPT.md) · **Korean PDF:** [`MANUSCRIPT_KO.pdf`](MANUSCRIPT_KO.pdf) (16쪽) · **Audit notice:** [`NOTICE.md`](NOTICE.md) · **기계판독 수치:** [`results/verified_numbers.json`](results/verified_numbers.json)

> **AlphaFold Server Output Terms of Use** apply to all AF3-derived numbers and figures (<https://alphafoldserver.com/output-terms>). No AF3 output coordinates (mmCIF), full-data JSON, PAE matrices or MSAs are redistributed.

---

## 1. 이 패키지는 무엇이고 무엇이 아닌가

**Claude Conjecture #93** (*Helical-repeat proteins of some testate amoebae may mark sites where editing adds adenosines to mitochondrial RNA*, Version 1, released 2026-12-17T16:19:47Z, <https://conjectures.claude.com/genome-gazing/93>, status conjecture/Open, `content_sha256 15046e6a…ee7f`)에 대한 **독립 컴퓨테이션 감사**다.

1. **Phase 1 — 공개 기록 재검증** (`docs/phase1-audit-2026-12-28.md`): 원문 주장 45/45 문자열 확인. EukProt v3 `EP01124`(*Arcella intermedia*, 37,366 ORF, SRR5396453 Trinity 조립)에서 motif2 `[ALIV][FILVM]E[YF][QNHD]G` **406 단백질 / 408 부위** vs 조성 기대 50.52 = **8.08×**; 119 단백질(69 Trinity 유전자, 34 complete ORF)이 15-aa 주기성 run ≥5. 대표 **P021970**(507 aa: 20×15-aa 배열 1–300 + linker 301–334 + `WYR` 도메인 335–507) lag-15 BLOSUM62 위상 0 **+4.21**(셔플 −0.51), Ribeiro 2020 `Am_tu_Aint_Contig_6905`와 100% 동일, 템플릿 없음.
2. **Phase 2 — AF3 6조건 × 5모델 = 30모델, 전부 `useStructureTemplate: false`**:

| 키 | 조건 | seed | 길이 | 핵심 결과 |
| :-: | --- | ---: | ---: | --- |
| **F** | P021970 full apo | 93001 | 507 aa | arr pLDDT 73.78–75.66; PAE arr–arr 21.90–22.40 Å; pTM 0.41–0.43 |
| **H** | P021970 helix-swap (20 unit 순서 교환) | 93002 | 507 aa | arr 75.30–75.81; PAE arr–arr 27.30–27.90 Å (**+5.4 Å; 5/5 분리**) |
| **S** | P021970 array-shuffle (잔기 셔플) | 93003 | 507 aa | arr **46.49–47.86** (−27.7 붕괴; 5/5 분리); PAE 29.30–30.30 Å |
| **P2** | P027270 full apo (독립 2호 동족체) | 93004 | 427 aa | arr **82.63–83.68**; PAE arr–arr **12.70 Å (5/5)**; dom 81.71–82.18 |
| **P2H** | P027270 helix-swap (13 unit 순서 교환) | 93005 | 427 aa | arr 79.51–80.09; PAE arr–arr **21.30–21.50 Å (+8.6–8.8; 5/5 분리)** — 2/2 동족체 재현 |
| **DO** | P021970 domain-only (잔기 336–507) | 93007 | 172 aa | pTM **0.70–0.73**; dom pLDDT **81.19–82.08**; PAE dom–dom **7.50–8.40 Å** → 전장 도메인(85.88–87.31; 3.00–3.30 Å)보다 −5.2 pLDDT·+4.5–5.4 Å (5/5 분리) — **배열/linker의 간접 안정화** |

- **템플릿-프리 검증:** `useStructureTemplate: false` 6/6; 출력 폴더 6개 모두 `templates/` 없음; **30/30 mmCIF에서 `_ma_template` 행 0**; 체인 A = 입력 서열(507 / 427 / 172 aa) 30/30 검증.
- **clash 감사:** `has_clash = 0.0` 30/30, 비결합 중원자쌍 <2.0 Å **0쌍**(최소 2.077–2.528 Å).
- **ranking_score 역전 함정:** 붕괴한 array-shuffle **m0–m2**(fraction_disordered 0.43–0.46, 배열 pLDDT 46.5–47.3)이 **ranking_score 0.62–0.63**을 받아 P021970 full-apo 5모델(0.54–0.56)·P027270 full-apo 5모델(0.57–0.61)·P027270 helix-swap 5모델(0.57–0.62) 모두를 앞선다(m0 0.63 기준); 정말 잘 접힌 domain-only(0.71–0.74)만 위에 있다. → 영역 pLDDT·블록 PAE를 사용할 것.
- **모든 지표는 원시 출력에서 코드로 재계산** → `results/verified_numbers.json` (30모델 행, 조건별 범위·평균, 70개 쌍별 비교, ranking_score 함정, clash 감사, Phase-1 재점검, 잔기 프로파일, 경계 민감도).

**주장하지 않는 것:** 16–18 nt 표적 서열 결합; RNA 대 dsDNA 선택; shifted-site 대조; 3-nt 인식코드; 고정 20-나선 솔레노이드; 도메인–배열 도킹; 습식 실험; 우선권. (표적 서열·408 편집부위·62.7 kb 미토게놈은 비공개 → 지어내지 않음). → `MANUSCRIPT.md` §4–5, `NOTICE.md` §4.

---

## 2. 패키지 구성

| 경로 | 내용 |
| --- | --- |
| `MANUSCRIPT.md` | 영문 본문 (Abstract, Ⅰ–Ⅶ, 부록 A–C) |
| `MANUSCRIPT_KO.pdf` | 국문 완역 PDF 16쪽 (표지·문서정보표·헤더/꼬리글·버전 이력에 `업데이트: 2026-12-28 16:31 KST`) |
| `figures/` | 그림 4장 (300 dpi PNG + 벡터 PDF): `fig1_periodicity_and_architecture`, `fig2_3arm_plddt_and_pae_ladder`, `fig3_ranking_score_disorder_trap`, `fig4_domain_only_stabilization` |
| `results/` | `verified_numbers.json`, `models_30.csv`, `comparisons.csv`, `phase1_recheck.json`, `residue_profiles.json`, `sha256_manifest.txt` |
| `scripts/` | `01_analyze_af3_30models.py` … `07_verify_package.py`, `04b_make_fig4_domain_only.py`, `README.md` |
| `inputs/` | AF3 작업 요청 JSON 6종 + `CONJ93_representatives.fasta` + `README_inputs.md` |
| `docs/` | `phase1-audit-2026-12-28.md` (Phase-1 보고서) |
| `terms_of_use.md` | AlphaFold Server Output Terms of Use |
| `CITATION.cff`, `NOTICE.md`, `LICENSE`, `LICENSE-DATA` | 인용·고지·라이선스 |

## 3. 재현

```bash
cd publish/conj93-arcella-repeat-audit
python3 scripts/01_analyze_af3_30models.py        # 원시 AF3 출력 필요 (--af3-root, 기본 ../../research/conjecture-93)
python3 scripts/02_make_fig1_periodicity_architecture.py
python3 scripts/03_make_fig2_ladder.py
python3 scripts/04_make_fig3_ranking_trap.py
python3 scripts/04b_make_fig4_domain_only.py
python3 scripts/05_write_manuscript_md.py
python3 scripts/06_build_ko_pdf.py
python3 scripts/07_verify_package.py --write-manifest
```

모든 스크립트는 환경변수 `CONJ93_UPDATE_TS`(기본 `2026-12-28 16:31 KST`)로 `업데이트: …` 스탬프를 일괄 변경한다. `01` 스크립트는 `inputs/` JSON과 원시 폴더의 `job_request.json`을 비교하고, mmCIF 서열·PAE 행렬·summary confidences에서 모든 지표를 재계산한다.

## 4. 인용

→ `CITATION.cff`. (v1.0.0 공개 프리프린트 — Version DOI [10.5281/zenodo.25709392](https://doi.org/10.5281/zenodo.25709392); Concept DOI [10.5281/zenodo.25709391](https://doi.org/10.5281/zenodo.25709391); 동반 방법론 프리프린트 [10.5281/zenodo.25705162](https://doi.org/10.5281/zenodo.25705162) 참조.)

## 5. 연락

Gilboda (@gilboda1), Ph.D. · ORCID 0009-0007-7658-6561

---

**업데이트: 2026-12-28 16:45 KST** · v1.0.0 공개 프리프린트 (Version DOI 10.5281/zenodo.25709392; Concept DOI 10.5281/zenodo.25709391) · Gilboda (@gilboda1), Ph.D. · ORCID 0009-0007-7658-6561
