# scripts/ — 재계산·그림·PDF·검증 (Claude Conjecture #93 독립 감사 패키지)

**업데이트: 2026-12-28 22:00 KST** · Version 1.1.0 (로컬 Major Revision; v1.0.0 발행 기록·DOI 10.5281/zenodo.25709392 유지; v1.1.0 Release/Zenodo 없음)

Python 3.12 (`numpy`, `matplotlib`, `reportlab`, `pymupdf`, `pypdf`, `fontTools`, `pillow`, `biopython`). 실행 순서:

| 단계 | 스크립트 | 입력 | 출력 |
| :-: | --- | --- | --- |
| 1 | `01_analyze_af3_30models.py` | 로컬 AF3 원시 출력 6폴더(`--af3-root`, 기본 `../../research/conjecture-93`) + `inputs/` JSON 6종 | `results/verified_numbers.json`, `models_30.csv`, `comparisons.csv`, `phase1_recheck.json`, `residue_profiles.json` |
| 2 | `02_make_fig1_periodicity_architecture.py` | `results/verified_numbers.json` | `figures/fig1_periodicity_and_architecture.{png,pdf}` |
| 3 | `03_make_fig2_ladder.py` | `results/verified_numbers.json`, `results/residue_profiles.json` | `figures/fig2_3arm_plddt_and_pae_ladder.{png,pdf}` |
| 4 | `04_make_fig3_ranking_trap.py` | `results/verified_numbers.json` | `figures/fig3_ranking_score_disorder_trap.{png,pdf}` |
| 4b | `04b_make_fig4_domain_only.py` | `results/verified_numbers.json` | `figures/fig4_domain_only_stabilization.{png,pdf}` |
| 5 | `05_write_manuscript_md.py` | `results/verified_numbers.json`, `results/phase1_recheck.json` | `MANUSCRIPT.md` |
| 6 | `06_build_ko_pdf.py` | `results/verified_numbers.json`, `figures/*.png`, `../../reports/assets/fonts/Noto*KR*.ttf` | `MANUSCRIPT_KO.pdf` |
| 7 | `07_verify_package.py` | 패키지 전체, PDF, `results/verified_numbers.json`, git | 표준출력 보고 (원하면 `--out PATH`로 JSON 저장; 저장소 밖 경로 권장); `--write-manifest`로 `results/sha256_manifest.txt` 생성 |

## 01_analyze_af3_30models.py

- **6조건 × 5모델 = 30모델**: P021970 full apo(93001), P021970 helix-swap(93002), P021970 array-shuffle(93003), P027270 full apo(93004), P027270 helix-swap(93005), P021970 domain-only(93007; 잔기 336–507, 172 aa, 배열·linker 없음).
- 조건 설정(디렉터리·prefix·seed·작업 이름·단백질 길이·영역 블록)은 스크립트 상단 `CONDITIONS`에 있고, **모델마다** mmCIF CA 서열·잔기 번호·체인 ID·PAE 행렬 크기·full-data 토큰을 대조해 체인 A = 입력 서열을 assert한다(30/30).
- `templates/` 디렉터리 부재, 30/30 mmCIF의 `_ma_template` 행 0, 입력 JSON과 `job_request.json`의 파싱 동등성 6/6을 검증한다. domain-only는 배열·linker 블록이 없어 관련 지표가 `null`이다.
- 지표: pLDDT(잔기별 all-atom B-factor 평균 → 영역 평균·중앙값), full-data PAE 블록 중앙값·평균(대각 포함; 배열–도메인은 배열 행 × 도메인 열), 회전반경·최대 Cα 폭·배열 내 접촉·배열–도메인 접촉/최소 거리, 비결합 중원자쌍 <2.0 Å 스캔(|서열 번호 차| ≥ 2), `ranking_score = pTM + 0.5×fraction_disordered − 100×has_clash` 분해, 쌍별 범위 분리 비교(70개), Phase-1 재점검(EukProt v3 EP01124 motif2 406/408 vs 50.52 = 8.08×; lag-15 BLOSUM62 위상 스캔과 200회 셔플; P021970[12:507] ↔ Ribeiro 2020 100%), 경계 민감도.
- 업데이트 스탬프는 환경변수 `CONJ93_UPDATE_TS`(기본 `2026-12-28 22:00 KST`)로 `results/verified_numbers.json → meta.update`에 기록된다.
- **원시 AF3 출력은 읽기만 하며 저장하지 않는다**(약관상 재배포 금지).

## 02–04b 그림 스크립트

- 각각 300 dpi PNG와 벡터 PDF를 함께 쓴다. 수치는 모두 `results/verified_numbers.json`(및 `residue_profiles.json`)에서 읽는다.
- Fig 1: P021970/P027270 도메인 구조, lag-15 BLOSUM62 위상 스캔, motif2 8.1× 농축. Fig 2: 6조건 30모델 — (A) 배열 pLDDT, (B) 도메인 pLDDT, (C) PAE 배열–배열, (D) PAE 도메인–도메인, (E) 잔기별 pLDDT 프로파일, (F) 사다리 산점도. Fig 3: `ranking_score` disorder 항(배열 포함 25모델) — 그림 파일 자체는 v1.0.0 이후 불변. Fig 4: P021970 domain-only vs 전장 도메인(예측 신뢰도 비교).

## 05_write_manuscript_md.py

- `results/verified_numbers.json`·`phase1_recheck.json`에서 수치를 읽어 영문 `MANUSCRIPT.md`(초록, 문서정보표, 버전 이력, 1–8장 — v1.1.0 신규 §4 제1~4차 독립 서열 분석 포함, 부록 A 30모델 표, 부록 B 판정표 20항목, 부록 C 용어)를 생성한다. v1.1.0은 단일 seed 의사반복·탐색적 기술 분리·예측 신뢰도 용어·공식 산식 기반 ranking_score 불일치·전역 clash 임계치·useStructureTemplate 추론 시 차단을 반영한다.

## 06_build_ko_pdf.py

- ReportLab A4 국문 완역(표지, 문서정보표, 초록, Ⅰ–Ⅷ장, 부록 A–C, 그림 1–4; 20쪽, v1.1.0). 등록 폰트는 `reports/assets/fonts/Noto*KR*.ttf` (상대경로 `../../reports/assets/fonts`).
- 업데이트 스탬프 `업데이트: … KST`가 표지·문서정보표(표 1)·모든 페이지 머리글/꼬리글·버전 이력에 들어간다.

## 07_verify_package.py

- PDF 페이지 수·바이트·SHA-256, 추출 텍스트의 금지 문자열(잘못된 학위 표기, 과장 표현, 금지 부정 표현) 0건, 글꼴 글리프 커버리지(누락 0), 페이지 여백 초과 블록 0, 업데이트 스탬프가 전 페이지에 있는지, `results/verified_numbers.json` 내부 정합(30모델·6조건·`_ma_template` 0·`templates/` 0·`has_clash` 0 30/30·70 비교·domain-only 값), 시크릿/전화번호/이메일 패턴 0건, `data/phase3/` 2파일 해시·레코드 수(124 레코드 / 175행), v1.1.0 핵심 수치 존재(MD/PDF), `sha256_manifest.txt` 전 파일 일치, `git status` clean·커밋 존재를 검사한다(저장은 `--out PATH`; 저장소 안에 쓰면 git status가 더러워지므로 저장소 밖 경로 권장).
