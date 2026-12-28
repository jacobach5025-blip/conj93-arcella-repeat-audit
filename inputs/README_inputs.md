# #93 AF3 v3 입력 패키지 — README

> **업데이트: 2026-12-28 16:31 KST**
> **이 패키지에 포함된 실행 입력(6작업 × 5모델 = 30모델):** `af3_93_p021970_full_apo.json`(93001) · `af3_93_p021970_helixswap.json`(93002) · `af3_93_p021970_arrayshuffle.json`(93003) · `af3_93_p027270_full_apo.json`(93004) · `af3_93_p027270_helixswap.json`(93005) · `af3_93_p021970_domain_only.json`(93007). 각 파일은 원시 출력 폴더의 `job_request.json`과 parse-동일하다(`results/verified_numbers.json → input_checks`). Phase-1에서 계획한 `AF3_93_P021970_array_linker`(93006)는 **실행되지 않았고 이 패키지에 없다**. 아래 7작업 표는 Phase-1 시점의 계획 기록이다.
>
> 검증: `scripts/06_validate_af3_inputs.py` → `results/af3_validation.json` (오류 0)

## 요약

- **7 작업 · 총 2,882 토큰** · 전부 `dialect: alphafoldserver` · `version: 3` · `useStructureTemplate: false` (단백질 체인) · `modelSeeds` 9 3001~93007 (전역 고유) · 이름 `^[A-Za-z0-9_]+$`.
- 대표 단백질 2개(전장 ORF, EukProt v3 EP01124 = *Arcella intermedia*, SRR5396453/PRJNA380424 Trinity 조립):
  1. **`AF3_93_P021970_full_apo`** — 507 aa. N-말단 **20 × 15-aa helix array**(잔기 2–301) + **34-aa linker**(302–335) + **172-aa nuclease-like domain**(336–507, `WYR` 336부터, motif2 `[ALIV][FILVM]E[YF][QNHD]G` at 0-based 431). Ribeiros 2020 조립의 `Am_tu_Aint_Contig_6905_...`(495 aa)와 **100% 동일**(12 aa N-말단 연장).
  2. **`AF3_93_P027270_full_apo`** — 427 aa. N-말단 **13 × 15-aa array**(0-based 2–197) + linker → `WYR` 235 + **nuclease-like domain** 193 aa. motif1 `E[LMIVF]D[IVL]` at 322, motif2 at 333.
- 대조군(조성 100% 동일):
  - `AF3_93_P021970_helixswap` — 20개 15-aa helix unit 순서를 seed 93으로 shuffle (unit multiset 동일, array 밖 동일).
  - `AF3_93_P021970_arrayshuffle` — array 300 aa 잔기를 seed 931로 residue-shuffle (조성 동일).
  - `AF3_93_P027270_helixswap` — 13개 unit 순서 shuffle (seed 932).
- 절단체(모듈 접힘 확인):
  - `AF3_93_P021970_array_linker` — 잔기 1–335 (array + linker만, 335 aa).
  - `AF3_93_P021970_domain_only` — 잔기 336–507 (nuclease-like domain 단독, 172 aa).

## 발사 순서 제안 (사용자 일일 한도 고려)

| 순위 | name | seed | 파일 | 길이(토큰) |
| :-: | --- | ---: | --- | ---: |
| 1 | `AF3_93_P021970_full_apo` | 93001 | `af3_93_p021970_full_apo.json` | 507 |
| 2 | `AF3_93_P021970_helixswap` | 93002 | `af3_93_p021970_helixswap.json` | 507 |
| 3 | `AF3_93_P027270_full_apo` | 93004 | `af3_93_p027270_full_apo.json` | 427 |
| 4 | `AF3_93_P027270_helixswap` | 93005 | `af3_93_p027270_helixswap.json` | 427 |
| 5 | `AF3_93_P021970_arrayshuffle` | 93003 | `af3_93_p021970_arrayshuffle.json` | 507 |
| 6 | `AF3_93_P021970_array_linker` | 93006 | `af3_93_p021970_array_linker.json` | 335 |
| 7 | `AF3_93_P021970_domain_only` | 93007 | `af3_93_p021970_domain_only.json` | 172 |

- 1·2가 본실험/대조 짝, 3·4가 두 번째 대표. 5는 array 서열 자체(조성)가 아닌 순서·패턴이 접힘에 미치는 영향, 6·7은 모듈별 접힘 확인용.
- 결과 ZIP은 관례대로 `research/conjecture-93/af3_<작업명 소문자>/`에 풀어 주세요.

## 만들지 않은 입력 (정직하게 막힌 부분)

- **표적 16–18 nt 서열 (RNA / dsDNA)**: 표적 서열을 알려면 (a) recognition-code 모델 또는 (b) 408 확정 편집부위 목록 + 62.7 kb 미토콘드리아 게놈(NCBI/ENA에 미등재)이 필요합니다. 둘 다 비공개라 **표적 서열을 지어내지 않았습니다**.
- 대응 대조군 **shifted-site / RNA vs dsDNA**도 같은 이유로 만들지 않았습니다.
- 표적이 확보되면: `AF3_93_P021970_full_apo`에 18-nt RNA(`rnaSequence`) 또는 dsDNA(상보 `dnaSequence` 2체인)를 붙인 작업 + 같은 서열을 2–3 nt 이동한 shifted-site 대조를 만들면 됩니다(총 ~543 토큰 수준).

## 명명·스키마

```json
[{"name":"AF3_93_P021970_full_apo","modelSeeds":["93001"],
  "sequences":[{"proteinChain":{"sequence":"...","count":1,"useStructureTemplate":false}}],
  "dialect":"alphafoldserver","version":3}]
```
- 이름에 마침표·공백 없음(과거 `OGG51547.1` Invalid 사례 회피).
- 서열은 20종 표준 AA만(정지코돈·X·U·O·B·Z 없음).
- 전체 메타: `AF3_93_manifest.json`; 검증 결과: `../results/af3_validation.json`; 대표 서열 FASTA: `CONJ93_representatives.fasta`.
