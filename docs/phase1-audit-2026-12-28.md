# 🧬 Claude Conjecture #93 — 유각(有殼) 아메바(testate amoebae)의 helical-repeat 단백질이 미토콘드리아 RNA 편집(아데노신 삽입) 부위를 표지한다? · 1단계 정밀 해부 및 AF3 준비

> **업데이트: 2026-12-28 14:16 KST**
>
> 작성: **Gilboda, Ph.D.** — 길보다 1인 연구실 배경 조사 (Phase 1, 로컬 전용 — 브라우저·메일·GitHub push·Zenodo·AF3 제출 없음)
> 원문: https://conjectures.claude.com/genome-gazing/93 — *"Helical-repeat proteins of some testate amoebae may mark sites where editing adds adenosines to mitochondrial RNA"*, **Version 1**, released 2026-12-17T16:19:47Z
> 검증 태그: `[원문확인]` 원문/페이지 직접 확인 · `[API실측]` 공개 API 직접 호출 · `[계산]` 본 보고서 스크립트 재현 · `[미확인]` 재현 못 함

| 항목 | 값 |
| --- | --- |
| **업데이트** | **2026-12-28 14:16 KST** |
| 난제 | **#93** · collection 1 · section `splicing` · v1 · **conjecture (Open)** · related 84, 142, 51, 174 |
| 제목 | Helical-repeat proteins of some testate amoebae may mark sites where editing adds adenosines to mitochondrial RNA |
| 카드 | "A minority of these proteins are predicted to target the sequence 16–18 nucleotides upstream of sites where mitochondrial RNA gains an extra adenosine." |
| 원문 해시 | `content_sha256: 15046e6a66e90ce663ce717923eee8cf71f60970213826a82d094e97558aee7f` (page.json md5 `2634af6cb533…` — `data/page-93-v1.live.json`) |
| 대표 단백질 (본 보고서 선정) | **EukProt v3 `EP01124_Arcella_intermedia_P021970`** (Trinity `TRINITY_DN3174_c0_g3_i1`, **507 aa**, complete ORF) — **20 × 15-aa helix array** + 34-aa linker + 172-aa nuclease-like domain |
| 두 번째 대표 | **`EP01124_Arcella_intermedia_P027270`** (Trinity `TRINITY_DN5296_c0_g1_i2`, **427 aa**, complete ORF) — 13 × 15-aa array + linker + 193-aa domain |
| 공개 조립체 | TSA **GIBP01** (12,718; PRJNA515423) · Ribeiro 2020 ORF 13,049 · **EukProt v3 EP01124** (37,366 ORF; SRR5396453/PRJNA380424) · Sexangularia TSA HBGL01 (16,940) |
| 선행 감사 | **0팀** (공개 인덱스 기준, 2026-12-28 14:00 KST) |
| AFDB 템플릿 순환 | **해당 없음** — *A. intermedia* UniProt 0건 → AFDB 모델 없음 · RCSB sequence search 0 hit · PF08373(RAP)·PF24308(DUF7487) hmmsearch 0 hit |
| **AF3 결정력** | **3/5** — apo fold · helix-array solenoid · nuclease-like domain 접힘 · helix-swap 순서 의존성은 시험 가능. **표적(16–18 nt) 결합은 표적 서열·인식코드 비공개로 시험 불가** |
| 준비된 입력 | AF3 v3 JSON **7종** (`inputs/`), 전부 문법 검증 통과 · **미제출** · 총 **2,882 토큰** |
| 1순위 JSON | `inputs/af3_93_p021970_full_apo.json` (seed 93001) |

---

## 0. 한 줄 결론

**확보 성공 — 다만 표적 서열은 못 얻었다.** 원문 TSA(GIBP01, 12,718)는 partial ORF를 걸러낸 탓에 이 계열이 사실상 빠져 있었으나, **EukProt v3의 *Arcella intermedia* 단백질 세트(EP01124, SRR5396453 Trinity 조립, 37,366 ORF)에서 motif2 `[ALIV][FILVM]E[YF][QNHD]G`가 우연 대비 8.0배(406 vs 기대 50.7) 농축**되어 원문의 helix-array 계열을 찾았다. 406개 중 **119개(69 유전자, 34 complete)가 15-aa 주기성 ≥5 helix**을 보였고, 대표 **P021970**(507 aa complete; 20 × 15-aa helix array + 34-aa linker + 172-aa nuclease-like domain)은 Ribeiro 2020 조립의 `Contig_6905` (495 aa)와 100% 동일하며 N-말단이 12 aa 더 완성돼 있다. AF3 v3 입력 7종(전장 apo 2 + helix-swap 2 + array-shuffle 1 + 절단체 2, 총 2,882 토큰)을 검증해 준비했다. 다만 **16–18 nt 상류 표적 서열**은 (a) recognition-code 모델, (b) 408 확정 편집부위 목록, (c) 62.7 kb 미토콘드리아 게놈이 모두 비공개여서 얻지 못했고, **지어내지 않았다** — 그래서 RNA vs dsDNA·shifted-site 대조는 미작성. **AF3 결정력 3/5** (구조적 타당성까지; 표적 서열이 확보되면 4.5/5). 선행 감사 0팀.

---

## 1. 원문 상태·주장 수치 전표 `[원문확인]` `[계산]`

### 1.1 원문 스냅샷 (2026-12-28 13:45–14:00 KST 라이브)

| 항목 | 값 |
| --- | --- |
| 제목 / 카드 | 위 표 참조 |
| 버전 | **Version 1** (kind `first`), released **2026-12-17T16:19:47Z** |
| 상태 | `status: conjecture` · `status_changed_at: null` · collection 1 · section `splicing` · related 84, 142, 51, 174 |
| 페이지 블록 | sig · sum · fig · ev-family · ev-placement · ev-relatives · ev-refit · questions(2) · refs(12) · dat1–dat7 |
| 파일 | `figure.svg`, `figures/ev-family-chart.svg`, `figures/ev-placement-chart.svg`, `figures/ev-relatives-chart.svg`, `figures/ev-refit-chart.svg`, `share.png` |
| 사이트 인덱스 | revision `1797962665`, 270건 — `93`: current_version 1, `conjecture`, `splicing`, first_released 2026-12-17T16:19:47Z |
| 저장 | `data/page-93-v1.live.json`, `data/site-index.live.json`, `data/conjecture-93.html`, `data/figure.svg`, `data/figures/` |

- 원문은 AlphaFold/PDB/AFDB 구조 예측을 전혀 사용하지 않았다 — 서열·read 통계·인식코드(신경망)만. `[원문확인]`

### 1.2 주장·수치 전표 (45/45 문자열 검증 통과 → `results/claims_inventory.json`)

| # | 주장 | 원문 수치 |
| --- | --- | --- |
| C1 | 확정 편집부위 | **408** 미토콘드리아 편집부위 = **147 A · 185 U · 40 C · 36 G** |
| C2 | RNA read 이중형 vs 단일형 | **144,127** vs **325**; DNA run은 거의 전부 단일형 |
| C3 | 주형가닥 break | **367 of 408**; 4·5 nt 떨어진 곳 break 없음; RNA상 미편집 40부위 중 **11**개에서 break |
| C4 | helix-array 유전자 | 약 **120** 유전자(3 sequencing project 전사체 조립); 116개 검사 중 **≥70 nuclease motif**, **≥20 ligase motif** (최소값) |
| C5 | nuclease motif 정규식 | `E[LMIVF]D[IVL]` 또는 `[ALIV][FILVM]E[YF][QNHD]G` |
| C6 | 인식코드 1차 | 90 array 중 **8개**가 확정 doubled-A 부위 **16–18 nt** 상류에서 최고 적합; scrambled ~1; matched unedited **1.0**; top-four **15 vs 4.3** |
| C7 | 2차 스코어러 | **106 arrays**, code가 **240 scrambled code** 능가, 7 foreign array 세트 능가; **30 of 534** 부위만 top-four 매치 |
| C8 | 추가 doubled-A | **129** 부위 추가; further public runs **386**개에서 확인 |
| C9 | pooled relatives | **421** proteins, **815** sites; shifted 대조 **z = 7.7**, helix-swap **z = 8.5**, 최강 게놈 제외 **~5.8**; 자유 거리 **z = 11.2**, *A. intermedia*보다 2 nt 가깝게; shifted 목록 **198**개 |
| C10 | 비교종 | *Cyclopyxis impressa* **96 arrays · 338 sites · 29 kb**, z = **1.4**; *A. vulgaris* 두 검정 모두 fit 없음 |
| C11 | 재학습(code refit) | **1,025** proteins 중 **149** exact (**137** distinct sites; 89 observed + 60 inferred); helix-swap **16.2**, context **12–16**; **136 of 149**가 다른 lineage에 동일 helix 없는 990 단백질; gene family 제외해도 **166**; phage-trained code **79** vs **10.8**; nuclease motif 보유 **174 of 1,025** |
| C12 | 학습 데이터 | phage nuclease loci **38,012** (IMG/VR 24,458 + 환경 조립 13,554) |
| C13 | 스캔 범위 | 부위 ±200 nt 내 same-strand **48,307** positions |
| C14 | 원문 자체 한계 | overfitting 가능성; blinded all-four P = **0.13**; pseudoreplication; MAG–핵 유전자 연결이 co-occurrence뿐; 174/1,025만 nuclease motif까지 조립; G·C 부위는 chance 수준; *A. vulgaris* fit 0 |

**원문이 스스로 적은 한계** `[원문확인]`: *"The excess matches could reflect overfitting, because the window and doubled-A focus were tuned to A. intermedia. Predicted targets did not significantly fit editing sites across all four nucleotides in a blinded analysis (P = 0.13)."* / *"The pooled fit could be pseudoreplicated, because the five relatives share sites and arrays by descent. Two tests found no fit in A. vulgaris…"* / *"Helix-array genes were tied to mitochondrial genomes only by co-occurrence in samples, and just 174 of 1,025 were assembled far enough to include nuclease motifs."* / *"Polymerase pausing or template-associated factors, rather than the helix-array proteins, could select editing sites."*

**데이터 블록 accessions**: SRA RNA SRR8447379·SRR8447378·SRR5396453·SRR8447778; DNA SRR30507790·SRR14932599; 미토게놈원 SRR38145046; relatives SRR26590653·SRR35066829·SRR22746140·SRR37794294·SRR11830844·ERR15371723·SRR22388220·SRR31947664·SRR28154514·SRR22372508·SRR22388035·SRR22387785; 비교종 SRR8447779·SRR33745826. → 21개 run, 총 **183.93 GB** FASTQ (`data/ena_runs_93.tsv`) `[API실측]`.

---

## 2. 선행연구·경쟁 감사 전수조사 — **공개 인덱스 기준 0팀**

> 원장: `results/novelty_ledger.json` · 원시 응답 `data/novelty/*.json`

| 소스 | 검색 (2026-12-28 13:59–14:16 KST) | 결과 |
| --- | --- | --- |
| DataCite | `"Claude Conjectures"` **71건 전수**(제목) — #93·Arcella·helical repeat 감사 0 · `"genome-gazing/93"` 0 · `"conjecture 93"` 17(전부 무관) · `"Arcella intermedia" AND "RNA editing"` 0 · `Arcella AND helix AND repeat` 0 · `"Arcella uspiensis"` 2(Zenodo 피규어, 무관) · `"testate amoeba" AND "RNA editing"` 0 · `GIBP00000000` 0 · `SRR8447379` 0 | **0** `[API실측]` |
| Zenodo API | 이전 감사들과 같이 HTTP 403(트래픽 차단) — **DataCite로 대체**(Zenodo DOI는 DataCite 등록) | `[미확인]`(Zenodo 자체 검색) |
| GitHub repo | `genome-gazing 93`(0) · `claude conjecture 93`(0) · `Arcella RNA editing`(0) · `Arcella helical repeat`(0) · `helical repeat nuclease RNA editing`(0) · `Arcella intermedia mitochondria`(0) · `Arcella intermedia transcriptome`(1 = `GiuliaRibeiro/Denovo_transcriptome_Arcella`, 원 논문 데이터 저장소 — 감사 아님) | **0** `[API실측]` |
| GitHub issues | `"genome-gazing/93"`(0) · `Arcella "RNA editing"`(0) | **0** `[API실측]` |
| Europe PMC | `"Claude Conjecture" AND 93`(0) · `Arcella AND "RNA editing"`(3, 전부 무관) · `Arcella AND transcriptome`(33, 감사 없음) · `"Arcella uspiensis"`(3: CSI-SSU 등) · `"helical repeat" AND "RNA editing"`(70: PPR/FASTK 리뷰 등 기존 문헌) | **0** `[API실측]` |
| OpenAlex | `Claude conjecture 93 arcella`(0) · 나머지 기존 문헌 | **0** `[API실측]` |
| Crossref | 넓은 검색어 3건 — 감사 문헌 없음 | **0** `[API실측]` |
| 허브 리더보드 | `rpinho/claude-conjectures` `leaderboard_100.json`에 **#93 없음** · EvoMeter 129 scorecard에 **Arcella/#93 없음** | **0** `[계산]` |
| 웹 검색 | `atomgrants.com` 미러(지원금 안내: $120,000 + $100,000 credits, 2026-12-17 접수 개시)만 존재 — 독립 감사 아님 | **0** `[검색]` |

**판정**: `#93`은 2026-12-28 현재 **공개 인덱스 기준 선행 감사 0팀** (공개 11일째). GitHub code search(인증 필요)·Zenodo 자체 검색·비공개 프리프린트·X/Bluesky는 `[미확인]`.

---

## 3. 공개 서열 확보 — 어디서 막혔다가 어디서 뚫렸나 `[API실측]` `[계산]`

### 3.1 공개 조립체·DB 전수 확인

| 자원 | 결과 |
| --- | --- |
| NCBI `nuccore` *Arcella intermedia* | **20건**: TSA master **GIBP00000000.1** + 19건 소형 18S/NAD9-NAD7 조각(<1.2 kb). **62.7 kb 미토게놈 없음** |
| NCBI `protein` / `assembly` / *A. uspiensis* | 각 **0** |
| UniProt *A. intermedia*·*A. uspiensis* | **0** (→ AFDB 모델 없음) |
| TSA (Arcellinida 전체) | **GIBP01** *A. intermedia* 12,718 + **HBGL01** *Sexangularia* sp. CB-2014 16,940 (그외 없음) |
| ENA: #93의 BioProject들(PRJNA515423/380424/513164/1268926/1454490 등)에 연결된 assembly | **0** (PRJNA1306690의 무관한 Burkholderiaceae MAG 5건뿐) |
| GitHub `GiuliaRibeiro/Denovo_transcriptome_Arcella` | Ribeiro 2020 원 논문 데이터: **AA 13,049** · NTD 13,049 · eggNOG/KEGG/GO 표 |
| **EukProt v3** | **`EP01124_Arcella_intermedia`** — SRR5396453(PRJNA380424)에서 Trinity로 따로 조립한 **단백질 37,366** (`EukProt_TCS.tar.gz`에서 스트리밍 추출) |
| SRA | 원문이 인용한 21 runs 합계 **183.93 GB** FASTQ — 로컬 조립 불가(4 CPU / **4 GB RAM**, MemTotal 4,023,792 kB) |

- 원문의 "three sequencing projects" = PRJNA515423(38 runs, TSA GIBP01) · PRJNA380424(SRR5396453) · PRJNA513164(SRR8447778). 그중 **공개 조립체가 있는 것은 PRJNA515423(TSA GIBP01)과 EukProt가 대신 조립한 SRR5396453(EP01124)** 둘. `[원문확인]` `[API실측]`
- PRJNA380424·PRJNA513164의 *Arcella* TSA는 없음(2017 MBE 논문 doi:10.1093/molbev/msx162은 raw 데이터만 PRJNA380424에 예치).

### 3.2 1차 시도(GIBP01 TSA·Ribeiro ORF)는 왜 안 잡혔나

| 데이터 | 총 길이 | motif1 `E[LMIVF]D[IVL]` | motif2 `[ALIV][FILVM]E[YF][QNHD]G` | 판정 |
| --- | ---: | ---: | ---: | --- |
| Ribeiro 13,049 ORF (4,174,896 aa) | 4.17 M aa | 861 (기대 974) | **15** (기대 17.1) | 우연 수준 |
| Sexangularia HBGL01 15,588 ORF (4,923,837 aa) | 4.92 M aa | 639 (기대 735) | 5 (기대 10) | 우연 이하 |
| **EukProt EP01124 37,366 ORF (13,156,747 aa)** | 13.16 M aa | 2,856 (기대 2,950) | **406 (기대 50.7) → 8.0×** | **계열 존재** |

- TSA GIBP01의 조립 이름이 `Am_tu_Aint_XX_Arceint_ORF.NoPartial.FinalTrans...`이고 원문 논문(Ribeiro 2020)도 "translating and removing partial sequences"를 명시 → **partial ORF 제거**로 helix-array 유전자 대부분(원문: "most of these genes were only partly assembled")이 빠진 것으로 보인다.
- 실제로 Ribeiro AA 안에도 **motif2 양성 15개 중 10개가 OG5_228870 계열**(예: `Contig_6905`, `Contig_4542`, `Contig_8092`, …)로 들어와 있다 — 완전한 몇 개만 남은 것.
- EukProt v3 메타(`data/eukprot_v3_included.txt`): `EP01124  Arcella_intermedia  …  SRR5396453 … assemble mRNA,translate mRNA  transcriptome  … Replaces EP00728, as it is more complete`.

### 3.3 EukProt EP01124에서 찾은 helix-array 계열

- **motif2 406 단백질 = 247개 Trinity 유전자**(isoform·fragment 포함), 그중 **complete ORF 106**; motif1·motif2 둘 다 가진 것 **211**.
- **15-aa 주기성** 검정: 45-aa 창의 평균 BLOSUM62(a_i, a_{i+15}) ≥ 0.5가 연속 **5창 이상** → **119 단백질 (69 유전자)**, 그중 **complete 34**.
  - 대조: P021970 array 잔기 shuffle 20회의 lag-15 BLOSUM 평균은 **−0.53**(범위 −0.66~−0.34); P001373 N-말단(0–220)에서도 lag 15/30/45/60 = +1.2/+1.2/+0.84/+0.72로 **period 15** 확인.
- motif1·motif2는 같은 보존 영역에서 **11 aa 간격**(motif1 p, motif2 p+11)으로 짝을 이룬다 — nuclease-like domain의 표지. (예: P027270 322/333, P001373 325/336, P027270, P001371 332/343 …)
- linker 길이(배열 끝~`WYR` 시작)는 대체로 **19–43 aa**(대표들은 33–40) — 원문의 "20–33-residue linker"와 대체로 부합.

**대표 후보 상위 (periodicity run 순)**

| ID | 길이 | run(창 수, ~helix) | array (0-based) | WYR 시작 | linker~ | ORF | motif1/motif2 |
| --- | ---: | ---: | --- | ---: | ---: | :-: | --- |
| **P021970** | **507** | **236 (~15.7)** | 14–295 | 335 | 40 | **complete** | – / 431 |
| P027637 | 379 | 183 (~12.2) | 0–228 | 257 | 29 | 5′partial | 344 / 355 |
| P001373 | 473 | 164 (~10.9) | 0–209 | 238 | 29 | 3′partial | 325 / 336 |
| P001374 | 472 | 164 | 0–209 | 238 | 29 | 3′partial | 325 / 336 |
| P029416 | 334 | 161 | 0–206 | 231 | 25 | partial | 317 / 328 |
| P014334 | 394 | 160 | 0–205 | 247 | 42 | partial | 334 / 345 |
| P018391 | 526 | 160 | 0–205 | 227 | 22 | partial | 312 / 323 |
| **P027270** | **427** | **154 (~10.3)** | 3–202 | 235 | 33 | **complete** | 322 / 333 |
| P027271 | 419 | 148 | 0–193 | 226 | 33 | complete | 313 / 324 |
| P023380 | 524 | 142 | 7–194 | 218 | 24 | partial | 305 / 316 |
| P031304 | 429 | 138 | 24–207 | 258 | 51 | complete | 345 / 356 |
| P033987 | 582 | 111 | 29–185 | 209 | 24 | complete | 296 / 307 |

### 3.4 대표 ORF 상세

**P021970** — `EP01124_Arcella_intermedia_P021970` · `TRINITY_DN3174_c0_g3_i1` · header `ORF type:complete len:508 (+), score=90.14 TRINITY_DN3174_c0_g3_i1:64-1587(+)` · 정지코돈 제외 **507 aa**
- N-말단 **20 × 15-aa helix units** (0-based 1–300; 첫 단위 시작 = 잔기 2). Phase offset 1에서 lag-15 BLOSUM 평균 **+4.21** (다른 offset은 ≤ +1.7).
- 단위 예: `FIGLCEKEAPGLLRT · QHTSLKQHNQQKGTV · NLNANVNAKAARNRD · YYEKNKEARKEKRRE · YYLRNKAVINKKNQE · … · YYNDNKEAIRLKMKN · NYLKHKEDRRIFFLT`
- **linker 34 aa** (301–334: `NKKPRRSKILVDPIRIQQFFGYATNKLFISSPDD`) → **domain 172 aa** (335–507; `WYRISRKQMLDIGG…`로 시작, motif2 at 431).
- **Ribeiro 2020 조립과 100% 동일**: `Am_tu_Aint_Contig_6905_length_1488_Arceint_OG5_228870` (495 aa) = P021970[12:507]; P021970가 N-말단 `MFIGLCEKEAPG` 12 aa 더 완성.

**P027270** — `EP01124_Arcella_intermedia_P027270` · `TRINITY_DN5296_c0_g1_i2` · header `ORF type:complete len:446 (-), score=97.83 TRINITY_DN5296_c0_g1_i2:6-1289(-)` · **427 aa**
- N-말단 **13 × 15-aa units** (offset 2; 2–197: `VKRCAVSYQHGLKGV · EGLSKDEKSREWHRV · YRLENRPALREKGRL · … · YYVHNVLVVRERSKE · YRVRNKAVVDEKNRL`)
- linker → `WYR` 235 → **nuclease-like domain 193 aa** (235–427); motif1 322, motif2 333.

### 3.5 못 얻은 것 (정직한 한계)

| 항목 | 상태 | 이유 |
| --- | --- | --- |
| **16–18 nt 상류 표적 서열 (RNA/DNA)** | `[미확보]` | 인식코드 모델 비공개 + 408 확정 편집부위 목록·62.7 kb 미토게놈 미등재 → 표적 서열을 **지어내지 않음** |
| 408 확정 편집부위·129 추가 부위 목록 | `[미확보]` | 원문 데이터 블록은 SRA run만 링크, 표 자체 미공개 |
| 62.7 kb 미토콘드리아 게놈 (SRR38145046) | `[미확보]` | NCBI/ENA 미등재; 2.84 GB 메타게놈에서 로컬 조립 불가 |
| relatives MAG 5종의 421 단백질 | `[미확보]` | MAG 자체 미등재 |
| 116·1,025 단백질 원 목록 | `[미확보]` | 비공개 |

---

## 4. 템플릿 순환성·구조 상동체 `[API실측]`

| 점검 | 결과 |
| --- | --- |
| AFDB 모델 | **없음** — *A. intermedia*/*A. uspiensis* UniProt 0건 |
| PDB 서열 상동체 | RCSB sequence search (P021970, E≤1, identity ≥25%) → **HTTP 204, 0 hit** |
| Pfam **PF08373** (RAP domain, 58 aa) hmmsearch | GIBP01_orfs·EP01124 모두 **0 hit** (E≤1e-5); GIBP01에서 가장 약한 hit score 15.3 / E 0.073 (`GIBP01003984`, 무시) |
| Pfam **PF24308** (DUF7487 repeat; 관련 난제 #59) hmmsearch | **0 hit** (E≤1e-5) — 이 계열은 DUF7487과 다른 새 반복 계열 |
| 원문의 유사성 언급 | "RAP 단백질처럼 helical-repeat + nuclease-like 도메인 배치"는 **배치 유추일 뿐** 서열 상동체 아님(우리 HMM 검색도 0) |
| 템플릿 순환 | **해당 없음** — AFDB/PDB 모두 없어 순환 위험 없음. 그래도 모든 입력은 `useStructureTemplate: false` |

---

## 5. AF3 v3 입력 패키지 (7작업 · 2,882 토큰 · 검증 통과 · 미제출)

> 매니페스트: `inputs/AF3_93_manifest.json` · 검증: `results/af3_validation.json` (`errors: []`) · 안내: `inputs/README_inputs.md`

| 순위 | name | seed | 파일 (`inputs/`) | 길이(토큰) | 성격 |
| :-: | --- | ---: | --- | ---: | --- |
| 1 | `AF3_93_P021970_full_apo` | 93001 | `af3_93_p021970_full_apo.json` | **507** | **본실험** — P021970 전장 apo |
| 2 | `AF3_93_P021970_helixswap` | 93002 | `af3_93_p021970_helixswap.json` | 507 | **대조** — 20개 15-aa unit 순서 교환(seed 93; multiset 동일) |
| 3 | `AF3_93_P027270_full_apo` | 93004 | `af3_93_p027270_full_apo.json` | **427** | 본실험 2 — P027270 전장 apo |
| 4 | `AF3_93_P027270_helixswap` | 93005 | `af3_93_p027270_helixswap.json` | 427 | 대조 — 13개 unit 순서 교환(seed 932) |
| 5 | `AF3_93_P021970_arrayshuffle` | 93003 | `af3_93_p021970_arrayshuffle.json` | 507 | 대조 — array 300 aa 잔기 shuffle(조성 100% 동일) |
| 6 | `AF3_93_P021970_array_linker` | 93006 | `af3_93_p021970_array_linker.json` | 335 | 절단체 — array+linker만(잔기 1–335) |
| 7 | `AF3_93_P021970_domain_only` | 93007 | `af3_93_p021970_domain_only.json` | 172 | 절단체 — nuclease-like domain 단독(336–507) |

**검증 항목 (`scripts/06_validate_af3_inputs.py`)** — 전부 PASS
- JSON 파싱 · top-level 1-item list · `dialect: "alphafoldserver"` · `version: 3` · `modelSeeds` 1개 숫자 문자열 · **seed 7개 전역 고유**.
- `name` 정규식 `^[A-Za-z0-9_]+$` (마침표·공백 0) · 단백질 20종 표준 AA만(정지코돈·X·U·O·B·Z 0) · `count: 1` · **`useStructureTemplate: false`**.
- 조성 일치: full == helixswap (P021970) ✔ · full == arrayshuffle ✔ · full == helixswap (P027270) ✔.
- helix-swap unit multiset 동일 · 순서 변경 확인 · array 밖 서열 동일 확인 ✔.
- 절단체: `array_linker == full[:335]` · `domain_only == full[335:]` ✔ · 길이 507/427/335/172 ✔.
- motif2 위치: P021970 0-based **431** ✔.

**AF3로 시험 가능한 것 (결정력 3/5)**
1. 20×15-aa array가 **α-솔레노이드**로 접히는가, linker(34 aa)를 건너 nuclease-like domain이 array 위에 어떻게 얹히는가 (pLDDT/PAE).
2. **helix-swap / array-shuffle 대조**: 접힘이 helix 순서·서열 패턴에 의존하는지 (동일 조성 통제).
3. **module 접힘**: array+linker 단독, domain 단독의 자립 접힘.
4. domain 172 aa가 **PD-(D/E)XK·RAP류 nuclease-like fold**와 닮았는지 (구조 비교, 서열 상동체 없음).

**AF3로 시험 불가 (표적 서열 비공개)**
- 16–18 nt 상류 표적 **RNA vs dsDNA** 결합, **shifted-site** 대조, 인식코드 삼중체(=helix→3 nt) 대응.
- 표적 서열이 확보되면 `full_apo`에 18-nt RNA(`rnaSequence`) 또는 dsDNA(상보 `dnaSequence` 2체인)를 붙인 작업과 2–3 nt 이동 대조를 바로 만들 수 있다(약 +30~40 토큰/작업).

**제출 메모**: 결과 ZIP은 관례대로 `research/conjecture-93/af3_<작업명>/`에 풀어 주세요. 이름·시드 충돌 없음. 1→2, 3→4가 짝이고, 5는 조성 통제, 6·7은 보조.

---

## 6. 다음 최단 경로 (표적 서열이 잠긴 곳을 여는 순서)

1. **(가장 빠름) Anthropic 공개 데이터 문의/공개 호소** — 원문 "Outputs"가 약속한 408 사이트·116 단백질 목록과 recognition-code가 CC-BY 4.0 "results"로 공개된다면 즉시 RNA/DNA AF3 작업 생성. 현재는 페이지 피드백 링크 외 접근 경로 없음(에이전트가 임의 접촉하지 않음).
2. **SRR38145046(2.84 GB, 21.4 M reads)에서 62.7 kb 미토게놈 조립** — 메모리 ≥16–32 GB 환경이면 megahit/SPAdes급으로 가능. 로컬(4 GB RAM)은 불가.
3. **PRJNA515423 38 runs 원본 재조립(partial 제거 전 단계)** — 48,511 contig(원 논문 Table 1)에서 partial까지 번역하면 배열 계열이 훨씬 더 나온다. 역시 메모리 큰 환경 필요(330 M reads).
4. **표적 부위의 독립 추정** — 우리가 119 array 서열을 확보했으므로, 인식코드가 공개되지 않아도 (i) 미토게놈을 조립하면 (ii) 추정 코드(PPR형 3-nt/helix 규칙)를 학습하는 것은 별도 연구 과제. 현재 데이터로는 불가.
5. 이미 만든 AF3 입력(apo·helix-swap)은 표적 없이도 **구조 타당성**만 먼저 확인 가능 — 09:00 한도 리셋 뒤 최저 비용 확인용.

---

## 7. 산출물 파일

| 경로 | 내용 |
| --- | --- |
| `research/conjecture-93/phase1-audit-2026-12-28.md` | **본 보고서** |
| `inputs/AF3_93_manifest.json` · `inputs/README_inputs.md` · `inputs/CONJ93_representatives.fasta` | AF3 매니페스트·안내·대표 서열 FASTA |
| `inputs/af3_93_*.json` (7) | AF3 v3 입력 JSON |
| `results/claims_inventory.json` | 원문 주장 45건 검증 (45/45) |
| `results/af3_validation.json` | AF3 입력 검증 결과 (errors 0, 2,882 tokens) |
| `results/sequence_search_summary.json` | 공개 DB·motif·family·HMM 탐색 수치 |
| `results/novelty_ledger.json` | 선행 감사 원장 |
| `data/page-93-v1.live.json`, `data/site-index.live.json`, `data/conjecture-93.html`, `data/figure.svg`, `data/figures/` | 원문 스냅샷 |
| `data/GIBP01.fasta(.gz)`, `data/GIBP00000000.1.gb` | TSA GIBP01 (12,718) + master record |
| `data/ribeiro_*` (AA/NT fasta, eggNOG/BlastKOALA ods, README) | Ribeiro 2020 원 논문 데이터 |
| `data/EP01124_Arcella_intermedia.fasta`, `data/eukprot/EP01124_Arcella_intermedia.fasta`, `data/eukprot_v3_included.txt` | EukProt v3 EP01124 단백질 + 메타 |
| `data/HBGL01.fasta` | Sexangularia TSA 대조 |
| `data/ena_runs_93.tsv`, `data/ena_study_*.tsv` | SRA/ENA 메타 |
| `data/hmm_hits_*.tsv`, `data/PF08373.hmm`, `data/PF24308.hmm`, `data/tsa_scan_orf_summary.json`, `data/helix_array_candidates_strict.json` | 스캔 결과·HMM |
| `data/novelty/*.json` | 선행 감사 원시 응답 |
| `scripts/01_scan_tsa.py` … `scripts/07_claims_and_summary.py` | 재현 스크립트 (01 TSA ORF/motif, 02 hmmsearch, 03 helix-array, 04 novelty, 05 AF3 생성, 06 검증, 07 주장 전표) |

---

## 8. 주의·한계 요약

- **대표 선정 기준**: "complete ORF + 15-aa 주기성 최대 + motif2 보유 + linker 20–40 aa"의 발견적 선택. 원문의 116 단백질·90 array 표와 1:1 대응은 확인 못 함(목록 비공개).
- EukProt EP01124는 **단일 run SRR5396453의 Trinity 조립**이므로 isoform/fragment 중복(406 → 247 유전자 → 119/69 유전자)이 있다. P021970은 Ribeiro 2020 조립 ORF(Contig_6905, 495 aa)와 **100% 동일**해 독립 조립 교차 확인됨.
- 원문의 motif 정규식으로 406개를 잡았을 뿐, 원문이 말한 "ligase motif" 정규식은 비공개라 우리는 검사하지 못함.
- 원문 자체가 overfitting(P=0.13 blinded)·pseudoreplication을 인정한 탐색적 결과이며, 본 보고서는 그 수치를 재현하지 않았다 — 재현에 필요한 편집부위/게놈이 비공개이기 때문.
- 본 보고서의 모든 수치는 `[원문확인]`/`[API실측]`/`[계산]`이며, AF3 예측은 아직 실행 전(로컬 전용 단계)이다.
