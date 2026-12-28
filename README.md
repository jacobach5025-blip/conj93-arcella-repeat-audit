# #93 *Arcella intermedia* 15-aa helical-repeat 단백질 P021970 — 독립 컴퓨테이션 프리프린트 패키지: AF3 6조건 × 5모델 = 30모델 (template-free) + Phase-3 제1~4차 독립 서열 분석(서열 축 종결) (v1.1.0 로컬 Major Revision; v1.0.0 공개 프리프린트 — Zenodo Version DOI 10.5281/zenodo.25709392; Concept DOI 10.5281/zenodo.25709391)

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.25709392-brightgreen.svg)](https://doi.org/10.5281/zenodo.25709392)
[![Concept DOI](https://img.shields.io/badge/Concept%20DOI-10.5281%2Fzenodo.25709391-blue.svg)](https://doi.org/10.5281/zenodo.25709391)
[![ORCID](https://img.shields.io/badge/ORCID-0009--0007--7658--6561-A6CE39.svg)](https://orcid.org/0009-0007-7658-6561)

**업데이트: 2026-12-28 22:00 KST** · **Version 1.1.0 — local major revision (not pushed; v1.0.0 Release and existing DOI 10.5281/zenodo.25709392 unchanged; no v1.1.0 Release or Zenodo record)** · **Published record: v1.0.0 (Release v1.0.0 · Zenodo record 25709392)** · **Resource type: Preprint (computational; not peer reviewed; no wet-lab data)**
**Author:** Gilboda (@gilboda1), Ph.D. · ORCID [0009-0007-7658-6561](https://orcid.org/0009-0007-7658-6561)
**Status:** 공개 프리프린트 v1.0.0 — GitHub [jacobach5025-blip/conj93-arcella-repeat-audit](https://github.com/jacobach5025-blip/conj93-arcella-repeat-audit) · Release [`v1.0.0`](https://github.com/jacobach5025-blip/conj93-arcella-repeat-audit/releases/tag/v1.0.0) (id 500508616) · Zenodo record [25709392](https://zenodo.org/records/25709392) (v1.0.0) · **동반 방법론 프리프린트: [10.5281/zenodo.25705162](https://doi.org/10.5281/zenodo.25705162)**. **v1.1.0 로컬 Major Revision(2026-12-28 22:00 KST) — 원격 push 없음; v1.0.0 Release·DOI 변경 없음; v1.1.0 Release/tag/Zenodo 없음.**
**Licence:** 문서·스크립트·그림·파생 데이터·입력 JSON CC BY 4.0 (`LICENSE`, `LICENSE-DATA`) · AF3 파생 지표는 AlphaFold Server Output Terms of Use (`terms_of_use.md`) — AF3 원시 출력(mmCIF·full-data·PAE 행렬·MSA)은 재배포하지 않음
**English manuscript:** [`MANUSCRIPT.md`](MANUSCRIPT.md) · **Korean PDF:** [`MANUSCRIPT_KO.pdf`](MANUSCRIPT_KO.pdf) (20쪽) · **Audit notice:** [`NOTICE.md`](NOTICE.md) · **기계판독 수치:** [`results/verified_numbers.json`](results/verified_numbers.json)

> **AlphaFold Server Output Terms of Use** apply to all AF3-derived numbers and figures (<https://alphafoldserver.com/output-terms>). No AF3 output coordinates (mmCIF), full-data JSON, PAE matrices or MSAs are redistributed.

---

## 0. v1.1.0 개정 요지 (로컬 전용; v1.0.0 발행 기록·DOI 무변경)

- **축 1 — 신규 §4: 2026-12-28 제1~4차 독립 서열 분석·피어리뷰 종결(서열 축 종결)**. P021970·P027270 인접 반복단위 유사성 순열검정(1~2차) → Lag-1 − Lag-2 감쇠 D·말단 위치 기여도 분해·Phase-1 선택 편향(3차) → 신규 EukProt v3 EP01124 동족체 175 ORF / 124 Trinity 유전자 독립 재현(4차; primary N ≥ 10 = 33 유전자, 시드 930301, 100,000회 순열) → `starts_M = 1` 16개 유전자 후속 검증(양측 AI 독립 재계산 100% 일치). 계열 전체의 내부 인접 유사성 증가는 **통계적으로 재현되지 않았고**(Primary 33 D = +0.1613, p = 0.10278; DOM 14 D = +0.1764, p = 0.17966), 보존된 공통 N말단 캡 반복 가설도 지지되지 않아 **서열 축을 종결**한다.
- **축 2 — 피어리뷰 Major Revision 표준 적용**: 초록 최상단에 **단일 seed 의사반복(조건당 5 diffusion samples = 실질 n = 1/조건, 조건·seed 효과 미분리)** 명시; `5/5`류 무중첩 표현은 **탐색적 기술통계(exploratory descriptive separation)**로 격하; 안정화/붕괴/결합 → **예측 신뢰도 상승/하락**으로 치환; P021970 원본 `PAE arr–arr 21.9–22.4 Å` 자체가 높음을 명시하고 “배열 순서가 AF3 상대 배치 예측 신뢰도에 영향을 미쳤다”로 절제; `ranking_score` 역전(0.62–0.63 > 0.56)은 공식 산식(`0.8·ipTM + 0.2·pTM + 0.5·fraction_disordered − 100·has_clash`)상 예상되는 **순위–계면 지표 불일치(알고리즘 결함 아님)**로 표기; `has_clash = 0.0`은 **공식 전역 충돌 임계치(체인 50% 초과 또는 100개 초과 충돌 원자)** 기준임을 명시; `useStructureTemplate = false`는 **추론 시 템플릿 차단(MSA·학습 기억은 유지)**임을 명시.
- **불변**: 기존 AF3 30모델의 `results/*.csv`·`results/*.json` 수치와 `figures/` 그림은 변경하지 않았다.

---

## 1. 이 패키지는 무엇이고 무엇이 아닌가

**Claude Conjecture #93** (*Helical-repeat proteins of some testate amoebae may mark sites where editing adds adenosines to mitochondrial RNA*, Version 1, released 2026-12-17T16:19:47Z, <https://conjectures.claude.com/genome-gazing/93>, status conjecture/Open, `content_sha256 15046e6a…ee7f`)에 대한 **독립 컴퓨테이션 감사**다.

1. **Phase 1 — 공개 기록 재검증** (`docs/phase1-audit-2026-12-28.md`): 원문 주장 45/45 문자열 확인. EukProt v3 `EP01124`(*Arcella intermedia*, 37,366 ORF, SRR5396453 Trinity 조립)에서 motif2 `[ALIV][FILVM]E[YF][QNHD]G` **406 단백질 / 408 부위** vs 조성 기대 50.52 = **8.08×**; 119 단백질(69 Trinity 유전자, 34 complete ORF)이 15-aa 주기성 run ≥5. 대표 **P021970**(507 aa: 20×15-aa 배열 1–300 + linker 301–334 + `WYR` 도메인 335–507) lag-15 BLOSUM62 위상 0 **+4.21**(셔플 −0.51), Ribeiro 2020 `Am_tu_Aint_Contig_6905`와 100% 동일, 템플릿 없음.

2. **Phase 2 — AF3 6조건 × 5모델 = 30모델, 전부 `useStructureTemplate: false`(추론 시 템플릿 차단만; MSA·학습 기억은 유지) — 조건당 seed 1개(5모델은 확산 표본 5개, 실질 n = 1/조건)**:

| 키 | 조건 | seed | 길이 | 핵심 결과 |
| :-: | --- | ---: | ---: | --- |
| **F** | P021970 full apo | 93001 | 507 aa | arr pLDDT 73.78–75.66; PAE arr–arr 21.90–22.40 Å(이 자체가 높음); pTM 0.41–0.43 |
| **H** | P021970 helix-swap (20 unit 순서 교환) | 93002 | 507 aa | arr 75.30–75.81; PAE arr–arr 27.30–27.90 Å (**+5.4 Å; 탐색적 기술 분리 5/5**) |
| **S** | P021970 array-shuffle (잔기 셔플) | 93003 | 507 aa | arr **46.49–47.86** (평균 −27.7, 예측 신뢰도 하락; 탐색적 5/5); PAE 29.30–30.30 Å |
| **P2** | P027270 full apo (독립 2호 동족체) | 93004 | 427 aa | arr **82.63–83.68**; PAE arr–arr **12.70 Å (샘플 5모델 모두)**; dom 81.71–82.18 |
| **P2H** | P027270 helix-swap (13 unit 순서 교환) | 93005 | 427 aa | arr 79.51–80.09; PAE arr–arr **21.30–21.50 Å (+8.6–8.8; 탐색적 5/5)** — 2/2 동족체 |
| **DO** | P021970 domain-only (잔기 336–507) | 93007 | 172 aa | pTM **0.70–0.73**; dom pLDDT **81.19–82.08**; PAE dom–dom **7.50–8.40 Å** → 전장 도메인(85.88–87.31; 3.00–3.30 Å)보다 −5.2 pLDDT·+4.5–5.4 Å (탐색적 5/5) — **배열/linker와 연관된 더 높은 도메인 예측 신뢰도** |

- **단일 seed 의사반복 (실질 n = 1/조건)**: 조건당 5모델은 한 seed의 diffusion sample 5개이며 조건 효과와 seed 효과는 분리되지 않는다. 본 패키지의 모든 `5/5`·`25/25`·`15/15` 무중첩 표현은 독립 검증이 아닌 **탐색적 기술 분리(exploratory descriptive separation)**다.
- **템플릿-프리 검증:** `useStructureTemplate: false` 6/6(추론 시 템플릿 차단만; MSA·학습 기억은 유지); 출력 폴더 6개 모두 `templates/` 없음; **30/30 mmCIF에서 `_ma_template` 행 0**; 체인 A = 입력 서열(507 / 427 / 172 aa) 30/30 검증.
- **clash 감사:** `has_clash = 0.0` 30/30 — **공식 전역 임계치(체인 50% 초과 또는 100개 초과 충돌 원자) 기준**이며, 직접 국소 스캔에서 비결합 중원자쌍 <2.0 Å **0쌍**(최소 2.077–2.528 Å)으로 일치.
- **ranking_score disorder 항 불일치(공식 산식; 알고리즘 결함 아님):** 공식 단일 체인 산식 `ranking_score = 0.8·ipTM + 0.2·pTM + 0.5·fraction_disordered − 100·has_clash`(단일 체인은 ipTM NaN → `pTM + 0.5 × fraction_disordered − 100 × has_clash`). 예측 신뢰도가 낮은 array-shuffle **m0–m2**(fraction_disordered 0.43–0.46, 배열 pLDDT 46.5–47.3)이 **ranking_score 0.62–0.63**을 받아 P021970 full-apo 5모델(0.54–0.56)·P027270 full-apo 5모델(0.57–0.61)·P027270 helix-swap 5모델(0.57–0.62) 모두를 앞선다(m0 0.63 기준); 잘 예측된 domain-only(0.71–0.74)만 위에 있다. → 영역 pLDDT·블록 PAE를 사용할 것.
- **모든 지표는 원시 출력에서 코드로 재계산** → `results/verified_numbers.json` (30모델 행, 조건별 범위·평균, 70개 쌍별 비교, ranking_score 분해, clash 감사, Phase-1 재점검, 잔기 프로파일, 경계 민감도).

3. **Phase 3 — 2026-12-28 제1~4차 독립 서열 분석(신규 §4, 서열 축 종결)**:
   - **1·2차:** P021970 원본 인접 일치 **76** vs 무작위 기대 **66.41 (+14.4%)**, 기존 Helix Swap 61(무작위 하위 18.89%), 단측 **p = 0.05388**(양 끝 고정 0.17214) — 비유의. P027270 **58** vs **42.62 (+36.1%)**, Helix Swap 39(하위 25.64%), **13! = 6,227,020,800 전수 DP 정확 순열검정 p = 0.000971**(양 끝 고정 0.003556, 앞 2개 고정 0.019111, 앞 3개 고정 0.035606, 앞 2개 제거 0.043717, 앞 3개 제거 0.052159, 앞 4개 제거 0.050072; 8검정 Bonferroni 0.00777·양 끝 0.02845, 56검정 ≈ 0.0544 → 확증적 주장 유보).
   - **3차:** P027270 전장 Lag-1 − Lag-2 감쇠 **D = +0.833**, **9개 조건 전부 p > 0.05**(전장 0.07828, 앞 3개 제거 0.28296, 앞 4개 제거 0.34691); P021970 D = −0.111(p = 0.60559). 수학적 점수 분해(인과 기여율 아님): P027270 초과 **+15.385 = 말단 기여 +2.930 (19.05%)**[N말단 +3.510, C말단 −0.580] + 잔여 **+12.455 (80.95%)**; P021970 말단 기여율 43.29%. Phase-1 선별 기준(45-aa 이동창 lag-15 BLOSUM62 ≥ 0.5 연속 5창) 자체가 인접 유사성과 직결 → 조건부 순열 p를 패밀리 전체의 독립 진화적 유의성으로 일반화하지 않음.
   - **4차:** 신규 EP01124 동족체 **175 ORF / 124 Trinity 유전자**, primary N ≥ 10 = **33 유전자**(P1+DOM 19, DOM 14), 시드 930301, 100,000회 순열, 첫 2개 단위 제거. **Primary 33:** Lag-1 5.0051, Lag-2 4.8439, **D = +0.1613**, 양성 21/33, **p = 0.10278**. **DOM 14:** 5.0638, 4.8873, **D = +0.1764**, 9/14, **p = 0.17966** (둘 다 비유의). DOM 경로도 규칙 R에 lag-15 BLOSUM62가 쓰여 완전 독립 확증 표본이 아니며, 대표 ORF 동률 규칙 차이로 6개 유전자(그중 2개 DOM) 변동 가능.
   - **4차 후속(`starts_M = 1` 16개 유전자, 양측 독립 재계산 100% 일치):** primary 33 중 31/33(93.9%) 단위 1 평균 불일치(중앙값 14.143) > 내부(10.255), 차이 +3.464; `starts_M = 1` 16개(complete 6 + 3prime_partial 10)에서 **16/16 (100%)** 14.00 vs 10.59(차이 +3.47; `starts_M = 0` 17개 14.14 vs 10.25, 15/17). 내부 컨센서스 일치 수 중앙값: 단위 1 **1.00**(6/16이 0/15), 단위 2 **3.00**, 내부 **7.94**(Leave-One-Out 6.34; 14/16). 유전자 간 교차 평균 완전일치 vs 조성 보존 무작위 기대: 단위 1 **0.975 vs 0.883**(5자리 이상 일치 쌍은 YY 반복 시작 P001373·P029416·P007808 사이만), 단위 2 **1.492 vs 1.048**, 내부 **3.342 vs 1.313**. 배열 시작은 P023380 하나만 ORF 시작(0), 나머지 15개는 3~96잔기 뒤.
   - **종결 결론(원문):** “신규 33개 유전자에서 내부 반복단위의 인접 유사성 증가는 통계적으로 재현되지 않았다. 첫 반복단위의 높은 이질성은 시작 메티오닌을 보유한 표본에서도 유지되었으나, 유전자 간 서열 보존성이 낮았으며 경계 추출 과정에서 비반복 선행 서열이 혼입되었을 가능성이 높다. 현재 자료는 보존된 공통 말단 캡 반복 가설을 지지하지 않는다. 독립적인 구조 정보가 확보될 때까지 서열 분석 축을 종결한다.”

**주장하지 않는 것:** 16–18 nt 표적 서열 인식; RNA 대 dsDNA 선택; shifted-site 대조; 3-nt 인식코드; 고정 20-나선 솔레노이드; 도메인–배열 도킹; 습식 실험; 우선권. (표적 서열·408 편집부위·62.7 kb 미토게놈은 비공개 → 지어내지 않음). → `MANUSCRIPT.md` §5–6, `NOTICE.md` §4.

---

## 2. 패키지 구성

| 경로 | 내용 |
| --- | --- |
| `MANUSCRIPT.md` | 영문 본문 (Abstract, 1–8장, 부록 A–C; §4 신규) |
| `MANUSCRIPT_KO.pdf` | 국문 완역 PDF 20쪽 (표지·문서정보표·헤더/꼬리글·버전 이력에 `업데이트: 2026-12-28 22:00 KST`) |
| `figures/` | 그림 4장 (300 dpi PNG + 벡터 PDF): `fig1_periodicity_and_architecture`, `fig2_3arm_plddt_and_pae_ladder`, `fig3_ranking_score_disorder_trap`, `fig4_domain_only_stabilization` (v1.0.0 이후 불변) |
| `results/` | `verified_numbers.json`, `models_30.csv`, `comparisons.csv`, `phase1_recheck.json`, `residue_profiles.json`, `sha256_manifest.txt` |
| `data/phase3/` | `phase3_extra_homologs_repeats.fasta` (유전자 대표 124 레코드) · `phase3_extra_homologs_metadata.tsv` (175 ORF 행, 35열) — 신규(§4) |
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

모든 스크립트는 환경변수 `CONJ93_UPDATE_TS`(기본 `2026-12-28 22:00 KST`)로 `업데이트: …` 스탬프를 일괄 변경한다. `01` 스크립트는 `inputs/` JSON과 원시 폴더의 `job_request.json`을 비교하고, mmCIF 서열·PAE 행렬·summary confidences에서 모든 지표를 재계산한다. v1.1.0의 §4 수치와 `data/phase3/` 2파일은 2026-12-28 제1~4차 서열 분석(`research/conjecture-93/phase3-homologs-2026-12-28.md`)에서 가져왔으며, `scripts/07_verify_package.py`가 해시·레코드 수(124 / 175행)와 핵심 수치 존재를 검증한다.

## 4. 인용

→ `CITATION.cff` (`version: 1.1.0`, 로컬 개정; v1.0.0 공개 프리프린트 — Version DOI [10.5281/zenodo.25709392](https://doi.org/10.5281/zenodo.25709392); Concept DOI [10.5281/zenodo.25709391](https://doi.org/10.5281/zenodo.25709391); 동반 방법론 프리프린트 [10.5281/zenodo.25705162](https://doi.org/10.5281/zenodo.25705162) 참조.)

## 5. 연락

Gilboda (@gilboda1), Ph.D. · ORCID 0009-0007-7658-6561

---

**업데이트: 2026-12-28 22:00 KST** · v1.1.0 로컬 Major Revision (v1.0.0 발행 기록·DOI 10.5281/zenodo.25709392 유지; v1.1.0 Release/Zenodo 없음) · Gilboda (@gilboda1), Ph.D. · ORCID 0009-0007-7658-6561
