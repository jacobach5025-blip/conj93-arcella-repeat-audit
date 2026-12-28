#!/usr/bin/env python3
# 업데이트: 2026-12-28 16:31 KST
"""06_build_ko_pdf.py — Claude Conjecture #93 독립 감사논문 국문 PDF 빌더 (ReportLab).

결과: publish/conj93-arcella-repeat-audit/MANUSCRIPT_KO.pdf
입력: results/verified_numbers.json, figures/fig1–fig3 *.png
폰트: reports/assets/fonts/Noto*KR*.ttf
"""
import os
import json

from reportlab.lib.pagesizes import A4
from reportlab.lib.colors import HexColor, white
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_LEFT, TA_JUSTIFY, TA_RIGHT
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.fonts import addMapping
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, PageBreak,
                                CondPageBreak, Table, TableStyle, Image, KeepTogether, Flowable,
                                NextPageTemplate)

UPDATE_TS = os.environ.get("CONJ93_UPDATE_TS") or "2026-12-28 16:31 KST"
STAMP = f"업데이트: {UPDATE_TS}"
VERSION = "v1.0.0"
DATADATE = "2026-12-28"

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.dirname(HERE)
ROOT = os.path.dirname(os.path.dirname(PKG))
FONT_DIR = os.path.join(ROOT, "reports", "assets", "fonts")
CHART_DIR = os.path.join(PKG, "figures")
DATA_PATH = os.path.join(PKG, "results", "verified_numbers.json")
OUT_PDF = os.path.join(PKG, "MANUSCRIPT_KO.pdf")

for name, fn in [
    ("NotoSansKR", "NotoSansKR-Regular.ttf"),
    ("NotoSansKR-Medium", "NotoSansKR-Medium.ttf"),
    ("NotoSansKR-Bold", "NotoSansKR-Bold.ttf"),
    ("NotoSerifKR-Regular", "NotoSerifKR-Regular.ttf"),
    ("NotoSerifKR-SemiBold", "NotoSerifKR-SemiBold.ttf"),
    ("NotoSerifKR-Bold", "NotoSerifKR-Bold.ttf"),
    ("NotoSerifKR-Black", "NotoSerifKR-Black.ttf"),
]:
    pdfmetrics.registerFont(TTFont(name, os.path.join(FONT_DIR, fn)))
addMapping("NotoSansKR", 0, 0, "NotoSansKR")
addMapping("NotoSansKR", 1, 0, "NotoSansKR-Bold")
addMapping("NotoSansKR", 0, 1, "NotoSansKR")
addMapping("NotoSansKR", 1, 1, "NotoSansKR-Bold")
addMapping("NotoSerifKR", 0, 0, "NotoSerifKR-Regular")
addMapping("NotoSerifKR", 1, 0, "NotoSerifKR-Bold")

NAVY = HexColor("#1B2A41")
NAVY_SOFT = HexColor("#2C4360")
SLATE = HexColor("#54657A")
INK = HexColor("#1F2937")
MUTED = HexColor("#6B7A8C")
LIGHT = HexColor("#8A97A8")
RULE = HexColor("#CBD3DD")
RULE_LIGHT = HexColor("#E1E6EC")
PANEL = HexColor("#F4F7FA")
GOLD = HexColor("#C8A45C")
GOLD_DARK = HexColor("#8A6A2C")
GREEN = HexColor("#2B6654")
RED_DARK = HexColor("#8E4139")
TERRA = HexColor("#B05A3C")
TERRA_DARK = HexColor("#8D452C")
TEAL = HexColor("#1F6F8B")

W, H = A4
LM = 46
RM = 46
CONTENT_W = W - LM - RM

# ------------------------------------------------------------------ data
D = json.load(open(DATA_PATH))
RM_ = D["ranges_means"]
TRAP = D["ranking_trap"]
CL = D["clash_audit"]
P1 = D["phase1_recheck"]
PR = P1["proteins"]
EUK = P1["eukprot_ep01124"]
MODELS = D["models"]
CONDS = D["conditions"]
ORDER = ["p021970_full_apo", "p021970_helixswap", "p021970_arrayshuffle", "p027270_full_apo", "p027270_helixswap"]
SHORT_KO = {"p021970_full_apo": "P021970 full apo", "p021970_helixswap": "P021970 helix-swap",
            "p021970_arrayshuffle": "P021970 array-shuffle", "p027270_full_apo": "P027270 full apo",
            "p027270_helixswap": "P027270 helix-swap", "p021970_domain_only": "P021970 domain-only"}


def R(cond, key, fmt="{:.2f}"):
    a, b = RM_[cond]["ranges"][key]
    if abs(a - b) < 1e-9:
        return fmt.format(a)
    return f"{fmt.format(a)}–{fmt.format(b)}"


def M(cond, key, fmt="{:.3f}"):
    return fmt.format(RM_[cond]["means"][key])


def esc(s):
    return str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


# ------------------------------------------------------------------ styles
S = {}
S["body"] = ParagraphStyle("body", fontName="NotoSansKR", fontSize=8.35, leading=13.05,
                           textColor=INK, alignment=TA_JUSTIFY, wordWrap="CJK", spaceAfter=3.4)
S["abstract"] = ParagraphStyle("abstract", fontName="NotoSansKR", fontSize=8.15, leading=12.7,
                               textColor=INK, alignment=TA_JUSTIFY, wordWrap="CJK", spaceAfter=3.4)
S["kw"] = ParagraphStyle("kw", fontName="NotoSansKR", fontSize=7.55, leading=11.3,
                         textColor=NAVY_SOFT, alignment=TA_LEFT, wordWrap="CJK")
S["ref"] = ParagraphStyle("ref", fontName="NotoSansKR", fontSize=6.2, leading=8.4,
                          textColor=INK, alignment=TA_LEFT, wordWrap="CJK", leftIndent=15,
                          firstLineIndent=-15, spaceAfter=1.3)
S["caption"] = ParagraphStyle("caption", fontName="NotoSansKR", fontSize=7.2, leading=10.0,
                              textColor=INK, wordWrap="CJK", alignment=TA_LEFT, spaceAfter=4)
S["note"] = ParagraphStyle("note", fontName="NotoSansKR", fontSize=6.4, leading=8.9,
                           textColor=MUTED, wordWrap="CJK", alignment=TA_LEFT, spaceAfter=6, spaceBefore=2.5)
S["figcap"] = ParagraphStyle("figcap", fontName="NotoSansKR", fontSize=7.15, leading=10.0,
                             textColor=INK, wordWrap="CJK", alignment=TA_LEFT, spaceBefore=2.5, spaceAfter=5)
S["h1"] = ParagraphStyle("H1", fontName="NotoSerifKR-Bold", fontSize=16.0, leading=21.0,
                         textColor=NAVY, wordWrap="CJK", spaceBefore=0, spaceAfter=2, alignment=TA_LEFT)
S["h1plain"] = ParagraphStyle("H1plain", fontName="NotoSerifKR-Bold", fontSize=16.0, leading=21.0,
                              textColor=NAVY, wordWrap="CJK", spaceBefore=0, spaceAfter=2, alignment=TA_LEFT)
S["h2"] = ParagraphStyle("H2", fontName="NotoSerifKR-Bold", fontSize=11.6, leading=15.8,
                         textColor=NAVY, wordWrap="CJK", spaceBefore=5.5, spaceAfter=2.1, alignment=TA_LEFT,
                         keepWithNext=1)
S["cell"] = ParagraphStyle("cell", fontName="NotoSansKR", fontSize=6.9, leading=9.55,
                           textColor=INK, wordWrap="CJK", alignment=TA_LEFT)
S["cellr"] = ParagraphStyle("cellr", parent=S["cell"], alignment=TA_RIGHT)
S["cellh"] = ParagraphStyle("cellh", fontName="NotoSansKR-Bold", fontSize=6.9, leading=9.55,
                            textColor=white, wordWrap="CJK", alignment=TA_LEFT)
S["cellf"] = ParagraphStyle("cellf", fontName="NotoSansKR-Bold", fontSize=6.9, leading=9.55,
                            textColor=NAVY, wordWrap="CJK", alignment=TA_LEFT)


class Rule(Flowable):
    def __init__(self, width, thickness=1.0, color=GOLD, space_before=4, space_after=6, align="left"):
        Flowable.__init__(self)
        self.width = width
        self.thickness = thickness
        self.color = color
        self.sb = space_before
        self.sa = space_after
        self.align = align
        self.height = thickness + space_before + space_after

    def draw(self):
        c = self.canv
        c.saveState()
        c.setFillColor(self.color)
        y = self.sa
        if self.align == "left":
            x = 0
        elif self.align == "center":
            x = (CONTENT_W - self.width) / 2.0
        else:
            x = CONTENT_W - self.width
        c.rect(x, y, self.width, self.thickness, fill=1, stroke=0)
        c.restoreState()


def P(text, style="body"):
    return Paragraph(text, S[style])


def h1(num, title, need=330):
    return [CondPageBreak(need),
            Paragraph(f'<font name="NotoSansKR-Bold" size="8" color="#C8A45C">{num}</font>',
                      ParagraphStyle("h1num", fontName="NotoSansKR-Bold", fontSize=8.5, leading=11,
                                     textColor=GOLD, spaceAfter=1)),
            Paragraph(title, S["h1"]),
            Rule(64, 2.2, NAVY, 2, 10, "left")]


def h2(text):
    return [CondPageBreak(260), Paragraph(f'<font color="#C8A45C">▍</font> {text}', S["h2"])]


def make_table(data, widths, header=True, first_bold=True, font_size=7.4, leading=10.5,
               aligns=None, zebra=True, header_bg=NAVY, top_pad=1.8, bottom_pad=1.8, pad_lr=3.6):
    rows = []
    for i, row in enumerate(data):
        rr = []
        for j, val in enumerate(row):
            if isinstance(val, Paragraph):
                rr.append(val)
                continue
            if header and i == 0:
                st = S["cellh"]
            elif j == 0 and first_bold:
                st = S["cellf"]
            elif aligns and j < len(aligns) and aligns[j] == "r":
                st = S["cellr"]
            else:
                st = S["cell"]
            st = ParagraphStyle(st.name + "_x", parent=st, fontSize=font_size, leading=leading)
            rr.append(Paragraph(str(val), st))
        rows.append(rr)
    t = Table(rows, colWidths=widths, repeatRows=1 if header else 0, hAlign="LEFT")
    cmds = [
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("LEFTPADDING", (0, 0), (-1, -1), pad_lr),
        ("RIGHTPADDING", (0, 0), (-1, -1), pad_lr),
        ("TOPPADDING", (0, 0), (-1, -1), top_pad),
        ("BOTTOMPADDING", (0, 0), (-1, -1), bottom_pad),
        ("LINEBELOW", (0, 0), (-1, -1), 0.4, HexColor("#DCE2E9")),
        ("LINEABOVE", (0, 0), (-1, 0), 0.9, NAVY),
        ("LINEBELOW", (0, -1), (-1, -1), 0.9, NAVY),
        ("BACKGROUND", (0, 0), (-1, 0), header_bg),
        ("TEXTCOLOR", (0, 0), (-1, 0), white),
    ]
    if zebra and len(rows) > 2:
        for r in range(1, len(rows)):
            if r % 2 == 0:
                cmds.append(("BACKGROUND", (0, r), (-1, r), HexColor("#F5F7FA")))
    if header:
        cmds.append(("LINEBELOW", (0, 0), (-1, 0), 0.9, NAVY))
    t.setStyle(TableStyle(cmds))
    return t


def table_block(num, title, table, note=None):
    items = [Spacer(1, 2),
             Paragraph(f'<font color="#1B2A41"><b>표 {num}.</b></font>  {title}', S["caption"]),
             table]
    items.append(Paragraph(note, S["note"]) if note else Spacer(1, 8))
    return KeepTogether(items)


def table_split(num, title, table, note=None):
    items = [Spacer(1, 2),
             Paragraph(f'<font color="#1B2A41"><b>표 {num}.</b></font>  {title}', S["caption"]),
             table]
    items.append(Paragraph(note, S["note"]) if note else Spacer(1, 6))
    return items


def figure_block(num, fname, caption, width=None):
    width = width or CONTENT_W
    path = os.path.join(CHART_DIR, fname)
    img = Image(path)
    ratio = img.imageHeight / img.imageWidth
    img.drawWidth = width
    img.drawHeight = width * ratio
    img.hAlign = "CENTER"
    return KeepTogether([
        Spacer(1, 4), img,
        Paragraph(f'<font color="#1B2A41"><b>그림 {num}.</b></font>  {caption} · 파일: <code>figures/{fname}</code>', S["figcap"]),
    ])


TITLE_KO = "Claude Conjecture #93 독립 컴퓨테이션 감사 — Arcella intermedia 15-aa helical-repeat 단백질 P021970의 AF3 30모델"


def draw_cover(c, doc):
    c.saveState()
    c.setFillColor(HexColor("#FBFAF7"))
    c.rect(0, 0, W, H, fill=1, stroke=0)
    c.setFillColor(NAVY)
    c.rect(0, H - 10, W, 12, fill=1, stroke=0)
    c.rect(0, 0, 7, H, fill=1, stroke=0)

    c.setFillColor(NAVY)
    c.setFont("NotoSansKR-Bold", 8.4)
    c.drawString(LM + 4, H - 70, "RESEARCH PAPER · PREPRINT", charSpace=2.0)
    c.setFillColor(SLATE)
    c.setFont("NotoSansKR", 7.2)
    c.drawRightString(W - LM, H - 70, f"데이터 기준일 {DATADATE} (KST) · {VERSION} · 로컬 빌드(미투고 · DOI pending)")
    c.setStrokeColor(RULE)
    c.setLineWidth(0.7)
    c.line(LM + 4, H - 84, W - LM, H - 84)

    c.setFillColor(NAVY)
    c.roundRect(LM + 4, H - 126, 500, 22, 2, fill=1, stroke=0)
    c.setFillColor(white)
    c.setFont("NotoSansKR-Bold", 6.6)
    c.drawCentredString(LM + 4 + 250, H - 119.5,
                        "CLAUDE CONJECTURE #93  ·  ARCELLA INTERMEDIA 15-AA HELICAL-REPEAT  ·  AF3 6 CONDITIONS × 5 MODELS = 30  ·  TEMPLATE-FREE")

    c.setFillColor(NAVY)
    c.setFont("NotoSerifKR-Black", 22.4)
    c.drawString(LM + 2, H - 188, "Claude Conjecture #93")
    c.setFont("NotoSerifKR-Black", 19.0)
    c.drawString(LM + 2, H - 224, "독립 컴퓨테이션 감사 — Arcella intermedia")
    c.drawString(LM + 2, H - 256, "15-aa helical-repeat 단백질 P021970의 AF3 30모델")
    c.setFillColor(SLATE)
    c.setFont("NotoSansKR-Medium", 7.0)
    c.drawString(LM + 4, H - 280,
                 "P021970 (507 aa) × 3팔 사다리(full apo·helix-swap·array-shuffle) + 독립 2호 동족체 P027270 (427 aa) full apo·helix-swap + P021970 domain-only (172 aa)")
    c.setFillColor(TERRA_DARK)
    c.setFont("NotoSansKR-Medium", 6.3)
    c.drawString(LM + 4, H - 297,
                 "— “배열은 서열 순서에 민감한 15-aa 나선 배열 · WYR 도메인은 독립 접힘(미도킹) · 고정 20-나선 솔레노이드는 미성립 · helix-swap PAE 분리 2/2 동족체 재현 · ranking_score 역전 함정”")
    c.setFillColor(MUTED)
    c.setFont("NotoSansKR", 6.4)
    c.drawString(LM + 4, H - 314,
                 "체인 검증(30/30): A = 단백질 (507 / 427 / 172 aa) · templates/ 0 · _ma_template 0행 · has_clash 0.0 = 비결합 겹침 0 · seed 93001–93007")
    c.setFillColor(GOLD)
    c.rect(LM + 4, H - 332, 54, 2.4, fill=1, stroke=0)

    c.setFillColor(NAVY)
    c.setFont("NotoSansKR-Bold", 8.0)
    c.drawString(LM + 4, H - 352, "핵심 수치 — AF3 6조건 × 5모델 = 30모델 (전수 재계산)", charSpace=0.6)

    px, py, pw, ph = LM + 4, H - 508, W - 2 * LM - 8, 124
    c.setFillColor(white)
    c.setStrokeColor(RULE_LIGHT)
    c.setLineWidth(0.7)
    c.roundRect(px, py, pw, ph, 3, fill=1, stroke=1)
    stats = [
        ("배열 pLDDT full / helix", "73.8–75.7 / 75.3–75.8",
         "array-shuffle 46.5–47.9 (−27.7)\nPAE 21.9–22.4 / 27.3–27.9 / 29.3–30.3 Å", TERRA),
        ("P027270 full / helix-swap", "82.6–83.7 / 79.5–80.1",
         "PAE 12.70 → 21.30–21.50 Å (+8.7; 5/5)\n1호 +5.4 Å와 2/2 동족체 재현", GREEN),
        ("WYR 도메인 · domain-only", "85.9–87.3 / 81.2–82.1",
         "전장 PAE 3.0–3.3 · 단독 7.5–8.4 Å\n단독 pTM 0.70–0.73 · −5.2 pLDDT", TEAL),
        ("ranking_score 역전 함정", "0.63 > 0.56",
         "array-shuffle m0–m2 0.62–0.63 (fd 0.43–0.46)\nfull 0.54–0.56 · P027270 0.57–0.62 · DO 0.72", RED_DARK),
    ]
    colw = pw / 4.0
    for i, (nm, val, sub, col) in enumerate(stats):
        cx = px + colw * i
        if i > 0:
            c.setStrokeColor(RULE_LIGHT)
            c.line(cx, py + 12, cx, py + ph - 12)
        c.setFillColor(col)
        c.setFont("NotoSansKR-Bold", 5.9)
        c.drawString(cx + 7, py + ph - 20, nm)
        c.setFillColor(NAVY)
        c.setFont("NotoSerifKR-Bold", 9.6 if len(val) > 16 else 12.0)
        c.drawString(cx + 6, py + ph - 49, val)
        c.setFillColor(MUTED)
        c.setFont("NotoSansKR", 4.5)
        for k, line in enumerate(sub.split("\n")):
            c.drawString(cx + 7, py + ph - 66 - k * 8.5, line)
        c.setFillColor(col)
        c.rect(cx + 7, py + 14, 28, 1.8, fill=1, stroke=0)

    c.setFillColor(GOLD)
    c.rect(LM + 4, H - 588, 2.2, 44, fill=1, stroke=0)
    c.setFillColor(HexColor("#33465C"))
    c.setFont("NotoSerifKR-Regular", 7.2)
    c.drawString(LM + 18, H - 548,
                 "“배열은 잔기 셔플에서 붕괴하고, 나선 단위 순서 교환에는 국소 나선을 유지하되 전역 자기정렬 PAE가 악화된다(P021970 +5.4 Å; P027270 +8.6–8.8 Å).”")
    c.drawString(LM + 18, H - 561,
                 "“WYR 도메인은 독립적으로 접히지만(도메인 pLDDT 85.9–87.3) 배열 위에 얹히지 않는다(배열–도메인 PAE 30.8–31.3 Å).”")
    c.drawString(LM + 18, H - 574,
                 "“P021970 full apo조차 PAE arr–arr 21.9–22.4 Å·pTM 0.41–0.43으로 고정 솔레노이드 미성립 — 표적 결합은 서열 비공개로 시험 불가.”")
    c.setFillColor(SLATE)
    c.setFont("NotoSansKR", 6.4)
    c.drawString(LM + 18, H - 588, "본 논문 Ⅳ장 논의 요지")

    c.setFillColor(NAVY)
    c.setFont("NotoSansKR-Bold", 8.0)
    c.drawString(LM + 4, H - 604, "가설 판정 한눈에", charSpace=0.6)
    vx, vy, vw, vh = LM + 4, H - 670, W - 2 * LM - 8, 56
    c.setFillColor(PANEL)
    c.setStrokeColor(RULE_LIGHT)
    c.roundRect(vx, vy, vw, vh, 2, fill=1, stroke=1)
    verdicts = [
        ("P021970 배열 접힘 (full apo)", "순서 의존 · 중간 신뢰", "pLDDT 73.8–75.7 · PAE 21.9–22.4 Å\nhelix-swap +5.4 Å · shuffle −27.7", TEAL),
        ("WYR 도메인 독립 접힘", "지지 · 미도킹 · 간접 안정화", "전장 dom 85.9–87.3 · PAE 3.0–3.3 · 접촉 0–3\n단독 81.2–82.1 · PAE 7.5–8.4 · pTM 0.70–0.73", GREEN),
        ("P027270 독립 동족체", "재현 · helix-swap 분리", "pLDDT 82.63–83.68 → 79.51–80.09\nPAE 12.70 → 21.30–21.50 Å (+8.7; 5/5)", GREEN),
        ("ranking_score 역전 함정", "역전 적발", "collapse m0–m2 0.62–0.63 >\nfull 0.54–0.56 · P027270 0.57–0.62", RED_DARK),
    ]
    vw4 = vw / 4.0
    for i, (h_, deg, verdict, col) in enumerate(verdicts):
        cx = vx + vw4 * i
        if i > 0:
            c.setStrokeColor(RULE_LIGHT)
            c.line(cx, vy + 8, cx, vy + vh - 8)
        c.setFillColor(col)
        c.setFont("NotoSansKR-Bold", 6.4)
        c.drawString(cx + 8, vy + vh - 14, h_)
        c.setFillColor(NAVY)
        c.setFont("NotoSansKR-Medium", 6.2)
        c.drawString(cx + 8, vy + vh - 27, deg)
        c.setFillColor(col)
        c.setFont("NotoSansKR-Bold", 5.0)
        for k, line in enumerate(verdict.split("\n")):
            c.drawString(cx + 8, vy + 17 - k * 7.2, line)

    c.setStrokeColor(RULE)
    c.setLineWidth(0.7)
    c.line(LM + 4, 172, W - LM, 172)
    meta = [
        ("데이터 기준일", "2026-12-28 (KST)", LM + 4),
        ("작성일", "2026-12-28", LM + 104),
        ("업데이트", UPDATE_TS, LM + 176),
        ("버전", VERSION, LM + 340),
        ("작성", "Gilboda (@gilboda1), Ph.D.", LM + 394),
    ]
    for lab, val, x in meta:
        c.setFillColor(MUTED)
        c.setFont("NotoSansKR-Bold", 6.2)
        c.drawString(x, 152, lab)
        c.setFillColor(GOLD_DARK if lab == "업데이트" else NAVY)
        c.setFont("NotoSansKR-Bold" if lab == "업데이트" else "NotoSansKR-Medium", 6.8 if lab != "작성" else 6.0)
        c.drawString(x, 135, val)
    c.setFillColor(MUTED)
    c.setFont("NotoSansKR-Bold", 6.6)
    c.drawString(LM + 4, 106, "문서 성격 · 자원 유형")
    c.setFillColor(NAVY)
    c.setFont("NotoSansKR-Medium", 7.2)
    c.drawString(LM + 4, 89, "로컬 프리프린트 패키지(Preprint · 미투고 · DOI pending (local build)) — 컴퓨테이션 · 동료심사 전 · 습식 실험 없음 · 작성: Gilboda (@gilboda1), Ph.D.")
    c.setFillColor(GOLD_DARK)
    c.setFont("NotoSansKR-Bold", 5.9)
    c.drawString(LM + 4, 72,
                 f"업데이트: {UPDATE_TS}  ·  버전 {VERSION}  ·  ORCID 0009-0007-7658-6561  ·  선행 감사 0팀(검색된 공개 인덱스)  ·  local build · DOI pending (local build)")
    c.setStrokeColor(RULE_LIGHT)
    c.line(LM + 4, 56, W - LM, 56)
    c.setFillColor(LIGHT)
    c.setFont("NotoSansKR", 5.9)
    c.drawString(LM + 4, 40,
                 "모든 수치는 scripts/01_analyze_af3_30models.py로 원시 AF3 출력에서 재계산 · AF3 출력은 Output Terms 적용 (좌표 재배포 없음)")
    c.drawRightString(W - LM, 40, "2026 © Gilboda")
    c.restoreState()


def _header_footer(c, doc):
    if doc.page == 1:
        return
    c.saveState()
    c.setFillColor(MUTED)
    c.setFont("NotoSansKR", 6.2)
    c.drawString(LM, H - 46, "Claude Conjecture #93 독립 감사 · Arcella intermedia 15-aa helical-repeat P021970 · AF3 6조건 30모델")
    c.drawRightString(W - RM, H - 46, f"PREPRINT · 업데이트 {UPDATE_TS}")
    c.setStrokeColor(RULE_LIGHT)
    c.setLineWidth(0.6)
    c.line(LM, H - 54, W - RM, H - 54)
    c.line(LM, 46, W - RM, 46)
    c.setFillColor(LIGHT)
    c.setFont("NotoSansKR", 5.9)
    c.drawString(LM, 33,
                 f"업데이트: {UPDATE_TS}  ·  {VERSION}  ·  ORCID 0009-0007-7658-6561  ·  로컬 패키지(미투고 · DOI pending (local build))  ·  AF3 Terms 적용  ·  의료 조언 아님")
    c.setFillColor(SLATE)
    c.setFont("NotoSansKR-Bold", 7.7)
    c.drawRightString(W - RM, 32.5, f"{doc.page:02d}")
    c.restoreState()


class PaperDoc(BaseDocTemplate):
    def __init__(self, filename, **kw):
        BaseDocTemplate.__init__(self, filename, pagesize=A4,
                                 leftMargin=LM, rightMargin=RM, topMargin=68, bottomMargin=62,
                                 title=TITLE_KO,
                                 author="Gilboda (@gilboda1), Ph.D.",
                                 subject="Claude Conjecture #93 독립 감사 — Arcella intermedia 15-aa helical-repeat protein P021970, AF3 4 conditions x 5 models = 20 models",
                                 keywords="Claude Conjecture 93; Arcella intermedia; helical repeat; WYR nuclease-like domain; P021970; P027270; EukProt EP01124; AlphaFold 3; template-free; ranking_score disorder trap",
                                 creator="Gilboda (@gilboda1), Ph.D.")
        frame_cover = Frame(LM, 56, CONTENT_W, H - 112, id="cover", leftPadding=0, rightPadding=0,
                            topPadding=0, bottomPadding=0)
        frame_body = Frame(LM, 56, CONTENT_W, H - 56 - 56, id="body", leftPadding=0, rightPadding=0,
                           topPadding=0, bottomPadding=0)
        self.addPageTemplates([
            PageTemplate(id="cover", frames=[frame_cover], onPage=draw_cover),
            PageTemplate(id="body", frames=[frame_body], onPage=_header_footer),
        ])


# ------------------------------------------------------------------ content
def build_story():
    st = []
    st.append(NextPageTemplate("body"))
    st.append(Spacer(1, 1))
    st.append(PageBreak())

    # ================= abstract + doc info =================
    st.append(Paragraph('<font name="NotoSansKR-Bold" size="8" color="#8C6A2C">ABSTRACT · 초록</font>',
                        ParagraphStyle("ab_label", fontName="NotoSansKR-Bold", fontSize=8.5, leading=11,
                                       textColor=GOLD_DARK, spaceAfter=2)))
    st.append(Paragraph("초록", S["h1plain"]))
    st.append(Rule(64, 2.2, NAVY, 2, 9, "left"))
    st.append(P(
        "<b>배경.</b> Claude Conjecture #93(버전 1, 2026-12-17T16:19:47Z; <code>conjectures.claude.com/genome-gazing/93</code>; "
        "<code>content_sha256 15046e6a…ee7f</code>; status conjecture/Open)은 «유각 아메바의 helical-repeat 단백질이 아데노신을 더하는 "
        "미토콘드리아 RNA 편집 부위를 표지할 수 있다»고 묻고, 카드는 «이 단백질들의 소수가 미토콘드리아 RNA가 아데노신을 얻는 "
        "부위에서 16–18 뉴클레오타이드 상류 서열을 표적으로 예측한다»고 적는다. 1단계 감사[6]는 EukProt v3 <code>EP01124</code>"
        "(<i>Arcella intermedia</i>, 37,366 ORF, SRR5396453의 Trinity 조립)에서 이 계열을 회수했다: 뉴클레아제 유사 motif2 "
        "<code>[ALIV][FILVM]E[YF][QNHD]G</code>가 아미노산 조성 기대값 50.7개 대비 <b>406 단백질</b>(8.0배)에서 나타났고, "
        "119 단백질(69 Trinity 유전자, 34 complete ORF)이 15-aa 주기성 run ≥5를 보였다. 대표 <b>P021970</b>(507 aa complete ORF: "
        "20×15-aa helix array, 34-aa linker, 172-aa <code>WYR</code> 뉴클레아제 유사 도메인)은 단위 위상에서 lag-15 BLOSUM62 평균 "
        "<b>+4.21</b> 대 셔플 대조 <b>−0.53</b>, Ribeiro 2020 독립 조립 <code>Am_tu_Aint_Contig_6905</code>(495 aa = P021970[12:507])와 "
        "100% 동일, 구조 템플릿 없음(UniProt 0, AlphaFold DB 0, RCSB 서열 검색 0, Pfam PF08373/PF24308 0 hit). 두 번째 완전 동족체 "
        "<b>P027270</b>(427 aa; 13×15-aa 배열; <code>WYR</code> 236; motif1 323·motif2 334)을 독립 재현 팔 두 개(<b>P027270 full apo</b>, <b>P027270 helix-swap</b>)로, 그리고 172-aa WYR 도메인만 모델링한 <b>P021970 domain-only</b>(잔기 336–507)를 독립 접힘 대조로 추가했다. "
        "2026-12-28 검색한 공개 인덱스에서 #93 선행 독립 감사는 <b>0팀</b>이었다(범위 한정 진술; 우선권 주장 아님). "
        "16–18 nt 표적 서열·408 확정 편집부위·62.7 kb 미토게놈은 비공개이며, 우리는 이를 재구성하거나 지어내지 않았다.", "abstract"))
    st.append(P(
        "<b>방법.</b> AlphaFold Server(AF3)[2] 단일 체인 작업 <b>6조건 × 5모델 = 30모델</b>, 전부 <code>useStructureTemplate: false</code>: "
        "<b>P021970 full apo</b>(seed <b>93001</b>), <b>P021970 helix-swap</b>(20개 helix unit 순서 교환, unit multiset·조성 동일; seed <b>93002</b>), "
        "<b>P021970 array-shuffle</b>(300-aa 배열 잔기 셔플, 조성 동일; seed <b>93003</b>), <b>P027270 full apo</b>(독립 동족체; seed <b>93004</b>), "
        "<b>P027270 helix-swap</b>(13개 helix unit 순서 교환, unit multiset·조성 동일; seed <b>93005</b>), <b>P021970 domain-only</b>(P021970 잔기 336–507, 172 aa, 배열·linker 없음; seed <b>93007</b>). "
        "출력 폴더 6개 모두 <code>templates/</code> 없음, <b>30/30 mmCIF에서 <code>_ma_template</code> 0행</b>; 체인 A는 모델마다 mmCIF 서열로 "
        "확인(<b>507 / 427 / 172 aa</b>, 포장 입력과 동일). 모든 수치는 <code>scripts/01_analyze_af3_30models.py</code>가 출력 mmCIF 좌표·"
        "full-data PAE 행렬·summary confidences에서 재계산했고, 1단계 서열 통계도 EukProt v3 FASTA에서 독립 재스캔했다.", "abstract"))
    st.append(P(
        "<b>결과.</b> (1) <b>1단계 재점검:</b> EukProt <code>EP01124</code>에서 motif2 <b>406 단백질 / 408 부위</b> 대 조성 기대 50.52개"
        "(pooled composition; <b>8.08배</b>); P021970 lag-15 위상 0 <b>+4.21</b>(200회 셔플 평균 −0.51, SD 0.12), P027270 <b>+5.50</b>(셔플 −0.48); "
        "P021970[12:507]은 Ribeiro 2020 <code>Contig_6905</code>와 100% 동일. "
        "(2) <b>P021970 3팔 사다리.</b> 배열 pLDDT: <b>" + R("p021970_full_apo", "plddt_array") + "</b>(full apo) → <b>" + R("p021970_helixswap", "plddt_array") +
        "</b>(helix-swap; full apo와 분리 안 됨) → <b>" + R("p021970_arrayshuffle", "plddt_array") + "</b>(array-shuffle; 평균 −27.7, 5/5 완전 분리). "
        "도메인 pLDDT: <b>" + R("p021970_full_apo", "plddt_domain") + "</b> → <b>" + R("p021970_helixswap", "plddt_domain") + "</b> → <b>" +
        R("p021970_arrayshuffle", "plddt_domain") + "</b>; linker: " + R("p021970_full_apo", "plddt_linker") + " → " + R("p021970_helixswap", "plddt_linker") +
        " → " + R("p021970_arrayshuffle", "plddt_linker") + ". PAE 배열–배열 중앙값: <b>" + R("p021970_full_apo", "pae_arr_arr_median") + " Å</b> → <b>" +
        R("p021970_helixswap", "pae_arr_arr_median") + " Å</b>(+5.4 Å; 5/5 완전 분리) → <b>" + R("p021970_arrayshuffle", "pae_arr_arr_median") + " Å</b>(+7.7 Å). "
        "PAE 도메인–도메인: " + R("p021970_full_apo", "pae_dom_dom_median") + " → " + R("p021970_helixswap", "pae_dom_dom_median") + " → " +
        R("p021970_arrayshuffle", "pae_dom_dom_median") + " Å; PAE 배열–도메인은 " + R("p021970_full_apo", "pae_arr_dom_median") + " / " +
        R("p021970_helixswap", "pae_arr_dom_median") + " / " + R("p021970_arrayshuffle", "pae_arr_dom_median") + " Å; pTM " +
        R("p021970_full_apo", "ptm") + " / " + R("p021970_helixswap", "ptm") + " / " + R("p021970_arrayshuffle", "ptm") + ". "
        "배열 회전반경 " + R("p021970_full_apo", "rg_array", "{:.1f}") + " → " + R("p021970_helixswap", "rg_array", "{:.1f}") + " → " +
        R("p021970_arrayshuffle", "rg_array", "{:.1f}") + " Å (최대 Cα 폭 " + R("p021970_full_apo", "array_max_span", "{:.0f}") + " → " +
        R("p021970_helixswap", "array_max_span", "{:.0f}") + " → " + R("p021970_arrayshuffle", "array_max_span", "{:.0f}") + " Å). "
        "(3) <b>독립 동족체 P027270 full apo:</b> 배열 pLDDT <b>" + R("p027270_full_apo", "plddt_array") + "</b>(중앙값 " + R("p027270_full_apo", "plddt_array_median") +
        "), linker " + R("p027270_full_apo", "plddt_linker") + ", 도메인 " + R("p027270_full_apo", "plddt_domain") + "(중앙값 " + R("p027270_full_apo", "plddt_domain_median") +
        "); PAE 배열–배열 <b>" + R("p027270_full_apo", "pae_arr_arr_median") + " Å (5/5 동일)</b>(P021970 full apo 대비 −9.5 Å), 도메인–도메인 " +
        R("p027270_full_apo", "pae_dom_dom_median") + " Å, 배열–도메인 " + R("p027270_full_apo", "pae_arr_dom_median") + " Å, pTM " + R("p027270_full_apo", "ptm") +
        "; 배열 Rg " + R("p027270_full_apo", "rg_array", "{:.1f}") + " Å. "
        "(4) <b>P027270 helix-swap(독립 동족체 순서 대조):</b> 배열 pLDDT <b>" + R("p027270_helixswap", "plddt_array") + "</b>(중앙값 " + R("p027270_helixswap", "plddt_array_median") +
        "; full apo 대비 −3.5, 5/5 분리), linker " + R("p027270_helixswap", "plddt_linker") + ", 도메인 " + R("p027270_helixswap", "plddt_domain") + "(중앙값 " + R("p027270_helixswap", "plddt_domain_median") +
        "); <b>PAE 배열–배열 중앙값 " + R("p027270_helixswap", "pae_arr_arr_median") + " Å</b>(P027270 full apo 12.70 Å 대비 +8.6–8.8 Å; 5/5 완전 분리), 도메인–도메인 " +
        R("p027270_helixswap", "pae_dom_dom_median") + " Å, 배열–도메인 " + R("p027270_helixswap", "pae_arr_dom_median") + " Å, pTM " + R("p027270_helixswap", "ptm") + ". "
        "helix-swap PAE 분리는 <b>2/2 독립 동족체</b>에서 재현된다(P021970 +5.4 Å; P027270 +8.6–8.8 Å). "
        "(5) <b>P021970 domain-only(172 aa, 잔기 336–507; 독립 접힘 대조):</b> 단독 WYR 도메인은 스스로도 자신있게 접힌다 — pTM <b>" + R("p021970_domain_only", "ptm") + "</b>, ranking " + R("p021970_domain_only", "ranking_score") + ", fraction_disordered " + R("p021970_domain_only", "fraction_disordered") + ", 도메인 pLDDT <b>" + R("p021970_domain_only", "plddt_domain") + "</b>(중앙값 " + R("p021970_domain_only", "plddt_domain_median") + "), PAE 도메인–도메인 " + R("p021970_domain_only", "pae_dom_dom_median") + " Å — 그러나 전장 P021970 안의 같은 도메인(" + R("p021970_full_apo", "plddt_domain") + "; " + R("p021970_full_apo", "pae_dom_dom_median") + " Å)보다 <b>−5.2 pLDDT 낮고 도메인–도메인 PAE는 +4.5–5.4 Å 느슨하다</b>(둘 다 5/5 분리). 배열–도메인은 배열을 파괴한 array-shuffle 도메인(" + R("p021970_arrayshuffle", "plddt_domain") + "; 분리 안 됨)과 통계적으로 같다. 즉 반복 배열·linker가 WYR 도메인을 <b>간접적으로 안정화(~+5 pLDDT, ~5 Å 더 단단한 도메인 PAE)</b>한다. "
        "(6) <b>ranking_score disorder 함정.</b> 단일 체인 AF3는 <code>ranking_score = pTM + 0.5 × fraction_disordered − 100 × has_clash</code>"
        "(Google DeepMind <code>alphafold3</code> <code>confidences.py</code>)이며, 30모델에서 최대 |잔차| 0.01(2자리 반올림)로 일치한다. "
        "붕괴한 array-shuffle <b>m0–m2</b>(fraction_disordered 0.43–0.46; 배열 pLDDT 46.5–47.3)가 <b>ranking_score 0.62–0.63</b>을 받아 "
        "P021970 full-apo 5모델(0.54–0.56)과 잘 접힌 P027270 full-apo 5모델(0.57–0.61; 배열 pLDDT 82.6–83.7) 모두를 앞선다; "
        "m0(0.63)은 P027270 helix-swap 5모델(0.57–0.62; 배열 pLDDT 79.5–80.1)도 앞선다. 조건 평균 ranking은 array-shuffle <b>0.576</b> &gt; P021970 full apo <b>0.552</b>이나 평균 배열 pLDDT는 <b>47.1 vs 74.7</b>; 잘 접힌 domain-only(평균 ranking 0.724)만 이 역전 위에 있다. "
        "(7) <b>clash 감사:</b> <code>has_clash = 0.0</code> 30/30 모델, 비결합 중원자쌍 &lt;2.0 Å <b>0쌍</b>(최소 2.08–2.53 Å) — #202와 달리 "
        "이번에는 플래그와 좌표가 일치한다.", "abstract"))
    st.append(P(
        "<b>결론.</b> AF3는 두 동족체 모두에서 <b>국소 나선 단위는 단위 순서 교환을 견디지만</b>(P021970 배열 pLDDT 변화 없음 75.3–75.8; P027270 79.5–80.1, −3.5만) <b>전역 배열 자기정렬은</b> "
        "단위 재배열에서 나빠지고(P021970 PAE +5.4 Å; P027270 +8.6–8.8 Å, 12.70 → 21.30–21.50 Å; 각 5/5 분리), <b>잔기 수준 셔플에서 접힘이 붕괴</b>하는(배열 pLDDT 46.5–47.9, 5/5 분리) "
        "15-aa 반복 배열을 지지한다. <code>WYR</code> 뉴클레아제 유사 도메인은 독립 구상 도메인으로 접히지만(P021970 도메인 pLDDT 85.9–87.3; "
        "P027270 full apo 81.7–82.2; P027270 helix-swap 82.6–83.3; 도메인–도메인 PAE 3.0–3.5 Å; 단독 domain-only조차 pTM 0.70–0.73·pLDDT 81.2–82.1) <b>배열 위에 도킹하지 않는다</b>(배열–도메인 PAE 29.4–31.5 Å; "
        "배열–도메인 Cα 접촉 &lt;8 Å: P021970 full apo 0–3, 그 외 0). 다만 전장 안의 도메인은 단독 domain-only보다 pLDDT +5.2·도메인 PAE 3.0–3.3 vs 7.5–8.4 Å로 <b>배열/linker에 의한 간접 안정화</b>를 보인다. 독립 동족체 P027270은 <b>더 강한 배열 자기정렬</b>"
        "(PAE 12.70 Å, 배열 pLDDT 82.63–83.68)에 도달한다. 그러나 <b>P021970 full-apo 배열조차 중간 신뢰도</b>(PAE 배열–배열 21.9–22.4 Å; "
        "pTM 0.41–0.43 &lt;0.5)이므로 <b>고정된 20-나선 솔레노이드는 성립하지 않았다</b>. 16–18 nt 표적 서열·408 편집부위·62.7 kb 미토게놈이 "
        "공개되지 않아 <b>표적 결합·RNA 대 dsDNA·shifted-site 대조·helix→3-nt 인식코드는 시험하지 못했다</b>(표적을 지어내지 않음). "
        "<code>ranking_score</code> 역전은 disorder가 많은 단일 체인 AF3 비교에 대한 일반 경고다: <b>영역 pLDDT와 블록 PAE를 사용하고, "
        "원시 ranking_score를 접힘 타당성 지표로 읽지 말라.</b> 습식 실험 없음.", "abstract"))
    st.append(Spacer(1, 2))
    st.append(P(
        "<b>키워드:</b> Claude Conjecture #93 · <i>Arcella intermedia</i> · 유각 아메바 · 15-aa helical-repeat 단백질 · WYR 뉴클레아제 유사 도메인 · "
        "EukProt v3 EP01124 · P021970 · P027270 · domain-only 구성 · AlphaFold 3 · AlphaFold Server · 템플릿-프리 · 조성 동일 셔플 대조 · helix-unit swap · "
        "<code>ranking_score</code> disorder trap · 구조 감사", "kw"))
    st.append(Spacer(1, 8))

    docinfo = [
        ["항목", "값"],
        ["제목", "Claude Conjecture #93 독립 컴퓨테이션 감사 — <i>Arcella intermedia</i> 15-aa helical-repeat 단백질 P021970: 6조건 30모델 AF3 템플릿-프리 감사(P021970 full-apo·helix-swap·array-shuffle 사다리 + 독립 동족체 P027270 full-apo·helix-swap + P021970 domain-only)"],
        ["저자 · ORCID", "Gilboda (@gilboda1), Ph.D. · ORCID 0009-0007-7658-6561"],
        ["버전 · 자원 유형", f"{VERSION} · <b>프리프린트(Preprint)</b> — 컴퓨테이션 기반, 동료심사 전, 습식 실험 없음 · 로컬 git 저장소 <code>publish/conj93-arcella-repeat-audit/</code>"],
        ["DOI", "<b>DOI pending (local build)</b> — 미발행·미투고 로컬 빌드; 동반 방법론 프리프린트 <code>10.5281/zenodo.25705162</code> (참조 문헌 [7])"],
        ["상태", "로컬 preprint 빌드 — 단일 로컬 커밋; <b>외부 push·Release·Zenodo·DOI 없음</b>"],
        ["<b>업데이트</b>", f"<b>{STAMP}</b>"],
        ["데이터 기준일", "2026-12-28 (KST): Phase 1 공개 스냅샷(13:45–14:16 KST) + AF3 출력(P021970 3팔, P027270 full apo·helix-swap, P021970 domain-only; 6폴더 × 5모델)"],
        ["난제", "Claude Conjecture <b>#93</b> · 버전 1 (2026-12-17T16:19:47Z) · <b>conjecture (Open)</b> · <code>content_sha256 15046e6a…ee7f</code> · section splicing · related 84, 142, 51, 174"],
        ["대표 단백질", "<code>EP01124_Arcella_intermedia_P021970</code> (507 aa; 20×15-aa 배열 1–300; linker 301–334; 도메인 335–507; WYR 336; motif2 432) · <code>EP01124_Arcella_intermedia_P027270</code> (427 aa; 13×15-aa 배열 3–198; linker 199–235; 도메인 236–427; WYR 236; motif1 323; motif2 334)"],
        ["AF3 입력", "제출 6작업 JSON(v3, dialect <code>alphafoldserver</code>, 전부 <code>useStructureTemplate: false</code>): P021970 full apo(<b>93001</b>), P021970 helix-swap(<b>93002</b>), P021970 array-shuffle(<b>93003</b>), P027270 full apo(<b>93004</b>), P027270 helix-swap(<b>93005</b>), P021970 domain-only(<b>93007</b>, 잔기 336–507, 172 aa) — 각 5모델 = <b>30모델</b>"],
        ["템플릿", "<b>6개 출력 폴더 모두 <code>templates/</code> 없음; 30/30 mmCIF에서 <code>_ma_template</code> 행 0</b>; <code>useStructureTemplate: false</code> 6/6"],
        ["체인 귀속 (모델별 검증)", "<b>A = 단백질</b>(P021970 3팔 507 aa · P027270 2팔 427 aa · P021970 domain-only 172 aa) — 단일 체인, 포장 입력 서열과 100% 동일, PAE 507×507 / 427×427 / 172×172, 토큰·원자 체인 ID 전부 A"],
        ["라이선스", "문서·표·그림 CC BY 4.0 (<code>LICENSE</code>, <code>LICENSE-DATA</code>) · AF3 파생 지표는 AlphaFold Server Output Terms of Use(<code>terms_of_use.md</code>)"],
        ["정직성 고지", "검색된 공개 인덱스에서 #93 선행 감사 0팀(우선권 주장 아님); 습식 실험 없음; 16–18 nt 표적·408 편집부위·62.7 kb 미토게놈 비공개 → 표적 결합 미시험; P021970 full-apo 배열 PAE 21.9–22.4 Å·pTM 0.41–0.43 → 고정 솔레노이드 미성립; 붕괴한 array-shuffle m0–m2의 ranking_score 0.62–0.63이 full-apo 0.54–0.56과 P027270 full-apo 0.57–0.61(m0은 helix-swap 0.57–0.62도)을 역전 → ranking 함정; has_clash 0.0은 비결합 겹침 0과 일치"],
    ]
    st.append(table_block(1, "문서 정보", make_table(docinfo, [82, 421], font_size=6.8, leading=9.0)))

    verhist = [
        ["버전", "작성일 · 업데이트", "내용"],
        ["<b>v1.0.0</b>", f"2026-12-28<br/><b>{STAMP}</b>",
         "초기 빌드(로컬 전용 패키지, <code>publish/conj93-arcella-repeat-audit/</code>; 미투고 · DOI pending (local build)). "
         "Phase 1 재점검(EukProt v3 EP01124 재스캔: motif2 406 단백질/408 부위 vs 기대 50.52 = 8.08배; P021970 lag-15 위상 0 +4.21, 셔플 −0.51; "
         "P027270 +5.50, 셔플 −0.48; P021970[12:507] = Ribeiro 2020 Contig_6905 100%). "
         "<b>AF3 6조건 × 5모델 = 30모델</b>(P021970 full apo 93001; helix-swap 93002; array-shuffle 93003; P027270 full apo 93004; P027270 helix-swap 93005; P021970 domain-only 93007) — 전부 "
         "<code>useStructureTemplate: false</code>, <code>_ma_template</code> 0행; 출력 mmCIF 서열로 체인 A 확인. 전 지표 원시 출력에서 재계산 → "
         "<code>results/verified_numbers.json</code>. 그림 1–4(300 dpi PNG+PDF), 30모델 전체 표(부록 A), 판정표(부록 B), 용어(부록 C), 국문 PDF."],
        ["—", f"<b>{STAMP}</b>",
         "문서 최종 업데이트 시각 — 표지·문서정보표(표 1)·모든 페이지 머리글/꼬리글·본 버전 이력에 동일 기재. ORCID 0009-0007-7658-6561; AF3 6조건(30모델) 실행 명시."],
    ]
    st.append(table_block(2, "버전 이력", make_table(verhist, [40, 102, 361], font_size=6.8, leading=9.0)))

    # ================= Ⅰ. 서론 =================
    st.extend(h1("Ⅰ", "서론"))
    st.extend(h2("1.1 난제 #93과 원문이 주장하는 것"))
    st.append(P(
        "Claude Conjecture #93(Anthropic, 버전 1, 2026-12-17T16:19:47Z; <code>conjectures.claude.com/genome-gazing/93</code>; status conjecture/Open; "
        "<code>content_sha256 15046e6a…ee7f</code>)은 «유각(testate) 아메바의 helical-repeat 단백질이 아데노신을 더하는 미토콘드리아 RNA 편집 부위를 "
        "표지할 수 있다»고 묻는다[1]. 카드는 «이 단백질들의 소수가 미토콘드리아 RNA가 아데노신을 얻는 부위 16–18 뉴클레오타이드 상류 서열을 "
        "표적으로 예측한다»고 적는다. 공개 페이지는 확정 편집부위 408개(147 A·185 U·40 C·36 G), RNA read 이중형 144,127 대 단일형 325, "
        "408 중 367 부위의 주형가닥 break, 3개 시퀀싱 프로젝트에 걸친 약 120개 helix-array 유전자(검사한 116개 중 ≥70개 뉴클레아제 motif, "
        "≥20개 ligase motif), 뉴클레아제 motif 정규식 두 개(<code>E[LMIVF]D[IVL]</code>, <code>[ALIV][FILVM]E[YF][QNHD]G</code>), "
        "1차 인식코드(90개 array 중 8개가 확정 doubled-A 부위 16–18 nt 상류에 최고 적합; top-four 15 대 4.3), 2차 스코어러(106 arrays 대 "
        "240 scrambled codes; 534부위 중 30개 top-four), 추가 doubled-A 129부위, pooled relatives(421 단백질, 815 부위; shifted z=7.7, "
        "helix-swap z=8.5, 자유거리 z=11.2), 코드 재학습(1,025 단백질 중 149 exact; 149 중 136개가 같은 helix 없는 다른 lineage; "
        "helix-swap 대조 16.2), phage nuclease loci 38,012개를 보고한다. 원문 스스로 과적합 가능성(blinded all-four P = 0.13), "
        "친척 간 pseudoreplication, helix-array 유전자와 미토게놈의 연결이 co-occurrence뿐임(1,025 중 174개만 nuclease motif까지 조립)을 "
        "한계로 적는다. 원문은 구조 예측을 전혀 사용하지 않았다.", "body"))
    st.append(P(
        "1단계 감사[6]는 원문 주장 45개 문자열을 검증(45/45)하고 공개 서열 자원에서 이 계열을 찾았다. TSA <code>GIBP01</code> "
        "<i>A. intermedia</i>(12,718 서열)는 partial ORF를 걸러낸 탓에 이 계열이 사실상 빠져 있었고, EukProt v3 단백질 세트 "
        "<code>EP01124</code>(37,366 ORF, SRR5396453의 Trinity 조립, PRJNA380424)에 계열이 있었다: motif2 <b>406 단백질</b>"
        "(조성 기대 50.7; 8.0배), 15-aa 주기성 기준(45-aa 슬라이딩 창 lag-15 BLOSUM62 평균 ≥0.5가 연속 5창 이상)을 통과한 "
        "<b>119 단백질(69 Trinity 유전자, 34 complete ORF)</b>. 완전 대표 두 개를 확보했다: <b>P021970</b>(507 aa: 20×15-aa helix array, "
        "34-aa linker, <code>WYR</code> 336에서 시작하는 172-aa 뉴클레아제 유사 도메인; motif2 432)과 <b>P027270</b>(427 aa: "
        "13×15-aa 배열, linker, <code>WYR</code> 236에서 시작하는 193-aa 도메인; motif1 323, motif2 334).", "body"))
    st.append(P(
        "<b>선행 감사 범위 진술.</b> 2026-12-28(13:59–14:16 KST) 공개 인덱스(DataCite[Zenodo DOI 포함], GitHub 저장소·이슈, Europe PMC, OpenAlex, "
        "Crossref, 커뮤니티 리더보드 2곳, 웹 검색; Zenodo 자체 API는 HTTP 403이라 DataCite로 대체)를 검색한 결과 <b>#93 선행 독립 감사 0팀</b>"
        "이었다. 기존 Ribeiro 2020 전사체 데이터 저장소와 원 논문 문헌만 나왔다. 이는 우선권 주장이 아니다.", "body"))

    st.extend(h2("1.2 감사 범위 — 6조건 × 5모델 = 30모델"))
    st.append(P(
        "이 작업은 주장의 구조적 부분에 대한 2단계 컴퓨테이션 시험이다. 공개 데이터로 시험 가능한 질문은 두 가지다: (i) 15-aa helical-repeat 배열이 "
        "과연 질서 있는 나선 배열로 접히는가, 그 접힘이 <b>15-aa 단위의 순서</b> 또는 <b>잔기 순서</b>에 의존하는가(조성 동일 대조); "
        "(ii) <code>WYR</code> 뉴클레아제 유사 도메인이 독립적으로 접히고 배열 위에 도킹하는가. 그래서 AF3 단일 체인 작업 "
        "<b>6개 × 5모델 = 30모델</b>을 모두 템플릿-프리로 실행하고, 포장한 스크립트로 출력 mmCIF 좌표·full-data PAE·summary confidences에서 "
        "모든 지표를 재계산했다. 설계는 <b>P021970 3팔 사다리</b>(full apo → helix-unit swap → array residue shuffle, 모두 조성 동일) "
        "더하기 <b>독립 동종체 재현 팔 두 개(P027270 full apo·helix-swap)</b>와 <b>P021970 domain-only</b>(잔기 336–507, 172 aa, 독립 접힘 대조; AF3 완료 후 추가)다. 주장의 표적 결합 부분(16–18 nt 상류 서열, RNA 대 dsDNA, "
        "shifted-site 대조, 인식코드)은 표적 서열과 미토게놈이 비공개라 <b>시험할 수 없다</b>; 우리는 지어내지 않았다.", "body"))

    # ================= Ⅱ. 방법 =================
    st.extend(h1("Ⅱ", "방법"))
    st.extend(h2("2.1 1단계 — 공개 기록 재검증과 독립 재스캔"))
    st.append(P(
        "전체 1단계 보고서는 <code>docs/phase1-audit-2026-12-28.md</code>, 연구 스냅샷 값은 <code>results/phase1_recheck.json</code>에 포장했다. "
        "<code>scripts/01_analyze_af3_30models.py</code>가 EukProt v3 <code>EP01124</code> FASTA(37,366 ORF; 종료 정지코돈 제외 13,135,759 잔기, "
        "정지코돈 포함 13,156,747 문자)을 motif 정규식 두 개로 독립 재스캔하고, pooled 아미노산 조성에서 motif2 기대 부위 수를 계산"
        "(\uc704\uce58 \uc218 = Σ(L−4))했으며, 두 단백질 배열의 lag-15 BLOSUM62 위상 스캔(15 위상; 셔플 대조 = 조성을 보존하는 200회 잔기 셔플, seed 93/932), "
        "구조 잔기·motif 위치, P021970[12:507] ↔ Ribeiro 2020 <code>Am_tu_Aint_Contig_6905_length_1488_Arceint_OG5_228870</code>(495 aa) "
        "동일성을 확인했다. 데이터베이스 검색 사실(NCBI·UniProt·RCSB·Pfam HMM·ENA/SRA)은 1단계 스냅샷에서 읽었고 라이브 재조회는 하지 않았다.", "body"))
    st.extend(h2("2.2 AlphaFold Server 작업·입력·템플릿-프리 검증·체인 동일성"))
    st.append(P(
        "AlphaFold Server(dialect <code>alphafoldserver</code>, version 3)에 단일 체인 작업 6개를 제출했다. 작업당 단백질 체인 1개, "
        "<code>useStructureTemplate: false</code>, <code>count: 1</code>, 5모델(조건당 seed 1개). 포장한 <code>inputs/</code> JSON 6종은 각 실행의 "
        "<code>job_request.json</code>과 parse-동일(6/6; <code>results/verified_numbers.json → input_checks</code>)이다. 출력 폴더 6개 모두 "
        "<code>templates/</code> 디렉터리가 없고, 문자열 <code>_ma_template</code>은 <b>30/30 mmCIF에서 0회</b> 나온다(스크립트가 줄 단위 검사).", "body"))
    t_inputs = [
        ["키", "작업명 · seed", "단백질(길이) · 블록(1-based)", "서열 설계", "모델"],
        ["<b>F</b>", "AF3_93_P021970_full_apo · <b>93001</b>", "P021970 (507 aa) · 배열 1–300 / linker 301–334 / 도메인 335–507", "야생형 전장 apo(기준 팔)", "5"],
        ["<b>H</b>", "AF3_93_P021970_helixswap · <b>93002</b>", "P021970 (507 aa) · 같은 블록", "20 × 15-aa helix unit 순서 교환(순열 [8,18,9,17,10,5,15,11,1,13,2,7,14,20,6,3,4,12,19,16]); unit multiset·조성 동일, 배열 밖 동일", "5"],
        ["<b>S</b>", "AF3_93_P021970_arrayshuffle · <b>93003</b>", "P021970 (507 aa) · 같은 블록", "300-aa 배열 잔기 셔플(272/300 위치 상이); 조성 동일; 배열 밖 동일", "5"],
        ["<b>P2</b>", "AF3_93_P027270_full_apo · <b>93004</b>", "P027270 (427 aa) · 배열 3–198 / linker 199–235 / 도메인 236–427", "독립 2호 동족체 전장 apo", "5"],
        ["<b>P2H</b>", "AF3_93_P027270_helixswap · <b>93005</b>", "P027270 (427 aa) · 같은 블록", "13 × 15-aa helix unit 순서 교환(순열 [4,3,5,8,6,1,12,7,10,13,11,2,9]); unit multiset·조성 동일, 배열 밖 동일", "5"],
        ["<b>DO</b>", "AF3_93_P021970_domain_only · <b>93007</b>", "P021970 잔기 336–507 (172 aa) · 도메인 1–172 (배열·linker 없음)", "<code>WYR</code> 뉴클레아제 유사 도메인 단독(<code>WYRISRKQML…</code>)", "5"],
    ]
    st.append(table_block(3, "AF3 입력·영역 블록·출력 체인 (6조건 × 5모델 = 30모델; 전부 useStructureTemplate: false)",
                          make_table(t_inputs, [24, 108, 140, 190, 41], font_size=6.2, leading=8.2)))
    st.append(P(
        "<b>서열.</b> P021970(507 aa): <code>MFIGLCEKEAPGLLRT…NEGTLKNEA</code> — 20개 단위가 잔기 2에서 시작(<code>FIGLCEKEAPGLLRT</code>, "
        "<code>QHTSLKQHNQQKGTV</code>, … <code>NYLKHKEDRRIFFLT</code>); <code>WYR</code> 336; motif2 432. P027270(427 aa): 13개 단위가 잔기 3에서 "
        "시작(<code>VKRCAVSYQHGLKGV</code>, <code>EGLSKDEKSREWHRV</code>, … <code>YRVRNKAVVDEKNRL</code>); <code>WYR</code> 236; motif1 323; "
        "motif2 334. 전체 서열은 <code>inputs/CONJ93_representatives.fasta</code>와 포장 JSON에 있다.", "body"))
    t_chain = [
        ["역할", "체인", "증거(모델별 assert)", "토큰 · 원자", "판정"],
        ["단백질 (P021970 3팔)", "A", "CA 서열 = 입력 507 aa, 잔기 1–507, chain ID 전부 A, PAE 507×507", "507 · 4,335", "통과 (15/15)"],
        ["단백질 (P027270 2팔)", "A", "CA 서열 = 입력 427 aa, 잔기 1–427, chain ID 전부 A, PAE 427×427", "427 · 3,653", "통과 (10/10)"],
        ["단백질 (P021970 domain-only)", "A", "CA 서열 = 입력 172 aa, 잔기 1–172, chain ID 전부 A, PAE 172×172", "172 · 1,426", "통과 (5/5)"],
        ["템플릿", "—", "출력 폴더 6개 모두 <code>templates/</code> 없음 · <code>_ma_template</code> 0행 (30/30 mmCIF)", "—", "통과"],
        ["입력 JSON", "—", "제출 <code>job_request.json</code> = 포장 <code>inputs/</code> (6/6); seeds 93001–93007; <code>useStructureTemplate: false</code> 6/6", "—", "통과"],
    ]
    st.append(table_block(4, "체인 동일성·템플릿-프리 검증 — 출력 mmCIF 서열과 full-data 토큰·원자 수로 30/30 확인",
                          make_table(t_chain, [66, 26, 300, 54, 57], font_size=6.3, leading=8.5)))
    st.extend(h2("2.3 영역 정의·지표·통계"))
    st.append(P(
        "<b>영역 블록(1-based 포함).</b> P021970: 배열 1–300, linker 301–334, 도메인 335–507(서열 정의 20×15-aa 단위는 잔기 2–301을 덮고 "
        "<code>WYR</code>은 336에서 시작; 블록 규약은 작업 지시/1단계 0-based 슬라이스를 한 잔기 이동한 것). P027270: 배열 3–198, linker 199–235, "
        "도메인 236–427(서열 정의 13×15-aa 단위는 3–197; <code>WYR</code> 236). P021970 domain-only: 도메인 1–172(= P021970 잔기 336–507; 배열·linker 블록 없음 — 배열 지표는 null). 경계 민감도 점검(<code>results/verified_numbers.json → "
        "boundary_sensitivity</code>)에서 블록 정렬·단위 정렬 배열 pLDDT 평균 차이는 모든 조건에서 ≤0.15 pLDDT로 결론이 바뀌지 않는다.", "body"))
    st.append(P(
        "<b>AF3 신뢰도.</b> pTM·ranking_score·fraction_disordered·has_clash는 <code>summary_confidences_*.json</code>에서 읽는다. <b>pLDDT</b>는 "
        "mmCIF B-factor에서 재계산한다: 잔기마다 모든 원자의 pLDDT 평균, 영역 pLDDT는 잔기별 평균의 평균(중앙값도 기록). <b>PAE</b>는 full-data "
        "N×N 행렬이다: 영역 내 PAE는 그 영역의 모든 쌍의 중앙값(1단계 지시대로 대각 포함), 배열–도메인 PAE는 배열 행 × 도메인 열의 중앙값. "
        "<b>구조 기하</b>는 Cα 좌표에서: 회전반경, 말단 간 거리, 최대 Cα 폭, 배열 내 Cα 접촉 &lt;8 Å(|i−j|≥4), 배열–도메인 Cα 접촉 &lt;8 Å, "
        "배열–도메인 최소 Cα·중원자 거리. <b>clash 스캔:</b> 비결합 중원자쌍 &lt;2.0 Å(|서열 번호 차|≥2)과 그 최소 거리. "
        "<b>ranking_score 공식:</b> 단일 체인 AF3에서 <code>iptm</code>은 NaN이므로 <code>ranking_score = pTM + 0.5 × fraction_disordered − "
        "100 × has_clash</code>(Google DeepMind <code>alphafold3</code> <code>src/alphafold3/model/confidences.py</code>, <code>_IPTM_WEIGHT = 0.8</code>, "
        "<code>_FRACTION_DISORDERED_WEIGHT = 0.5</code>, <code>_CLASH_PENALIZATION_WEIGHT = 100.0</code>; <code>docs/output.md</code>에도 기재). "
        "summary 값은 2자리로 저장되어 공식 적합의 최대 |잔차|는 0.01이다.", "body"))
    st.append(P(
        "<b>통계.</b> 조건당 5모델은 seed 하나를 공유하는 의사반복이며 생물학적 반복이 아니다. 두 조건(5 vs 5) 비교는 범위·평균, 두 5모델 "
        "범위의 완전 분리 여부, 25쌍 중 방향성 교차쌍 수, 그리고 완전 분리일 때만 교환가능성 가정의 정확 양측 순열확률(2/252 = 0.00794)을 "
        "보고한다. 분리되지 않은 지표에는 p값을 붙이지 않는다.", "body"))

    # ================= Ⅲ. 결과 =================
    st.extend(h1("Ⅲ", "결과"))
    st.extend(h2("3.1 1단계 재점검 — EukProt v3 EP01124 계열 회수 확인 (그림 1)"))
    t_p1 = [
        ["항목", "검증된 값"],
        ["EukProt v3 <code>EP01124</code>", "37,366 ORF · 종료 정지코돈 제외 13,135,759 잔기(포함 13,156,747 문자) · SRR5396453(PRJNA380424) Trinity 조립"],
        ["motif2 <code>[ALIV][FILVM]E[YF][QNHD]G</code>", f"<b>{EUK['motif2_proteins']} 단백질 / {EUK['motif2_sites']} 부위</b> 대 pooled 조성 기대 {EUK['motif2_expected_sites_pooled_composition']} → <b>{EUK['motif2_enrichment']}배</b> (1단계 보고: 406 vs 50.7 = 8.0배)"],
        ["motif1 <code>E[LMIVF]D[IVL]</code>", f"{EUK['motif1_proteins']} 단백질(우연 수준)"],
        ["15-aa 주기성(1단계 스냅샷)", "motif2 406 단백질 중 119 단백질(69 Trinity 유전자; 34 complete ORF)이 45-aa 창 lag-15 BLOSUM62 평균 ≥0.5 연속 ≥5창 통과"],
        ["P021970 구조", "507 aa · 20×15-aa 단위(잔기 2–301; 위상 0 = 잔기 2) · <code>WYR</code> 336 · motif2 432 · motif1 없음"],
        ["P021970 lag-15 BLOSUM62", f"<b>위상 0 = +{PR['P021970']['phase0_value']:.2f}</b>; 다른 위상 최대 +{PR['P021970']['max_other_phase_value']:.2f}(offset 4), 음수 위상 6개; 셔플 대조(200회) 평균 <b>{PR['P021970']['shuffle_control_200']['mean']:+.2f}</b>(SD {PR['P021970']['shuffle_control_200']['sd']:.2f}; 범위 {PR['P021970']['shuffle_control_200']['min']:+.2f}…{PR['P021970']['shuffle_control_200']['max']:+.2f})"],
        ["P027270 구조", "427 aa · 13×15-aa 단위(잔기 3–197; 위상 0 = 잔기 3) · <code>WYR</code> 236 · motif1 323 · motif2 334"],
        ["P027270 lag-15 BLOSUM62", f"<b>위상 0 = +{PR['P027270']['phase0_value']:.2f}</b>; 다른 위상 최대 +{PR['P027270']['max_other_phase_value']:.2f}; 셔플 대조 평균 <b>{PR['P027270']['shuffle_control_200']['mean']:+.2f}</b>(SD {PR['P027270']['shuffle_control_200']['sd']:.2f})"],
        ["독립 조립 교차 확인", "P021970[12:507](495 aa)이 Ribeiro 2020 <code>Am_tu_Aint_Contig_6905_length_1488_Arceint_OG5_228870</code>과 <b>100% 동일</b>(1건)"],
        ["템플릿 순환성", "UniProt <i>A. intermedia</i> 0; AlphaFold DB 0; RCSB 서열 검색 0 hit; Pfam PF08373(RAP)·PF24308(DUF7487) hmmsearch 0 hit(E ≤ 1e-5)"],
        ["선행 감사", "2026-12-28 공개 인덱스 검색 0팀(범위 한정; 우선권 주장 아님)"],
        ["미확보 입력", "16–18 nt 표적 서열 · 408 확정 편집부위 · 62.7 kb 미토게놈(SRR38145046) · 친척 MAG · 116/1,025 목록 — <b>비공개; 지어내지 않음</b>"],
    ]
    st.append(table_block(5, "1단계 재점검 (이 패키지에서 독립 재계산, results/phase1_recheck.json)",
                          make_table(t_p1, [142, 361], font_size=6.7, leading=8.9)))
    st.append(P(
        "<b>1단계 표현 한 곳 정정.</b> 1단계 보고서는 P021970의 0이 아닌 위상이 모두 ≤ +1.7이라 적었지만, 우리 위상 스캔은 지배 위상 +4.21 "
        "(위상 0) 외에 두 번째·세 번째 양의 위상(+3.21 offset 4; +2.21 offset 5) 뒤에 음수 위상 6개가 온다. 15-aa 주기성 결론(단위 위상 "
        "지배 +4.21 대 셔플 −0.51)은 변하지 않으며, 표현만 정정한다.", "body"))
    st.append(figure_block(1, "fig1_periodicity_and_architecture.png",
                           "Claude Conjecture #93 — 1단계 재점검: P021970(20×15-aa)과 P027270(13×15-aa) 도메인 구조, lag-15 BLOSUM62 위상 스캔"
                           "(위상 0 +4.21 / +5.50 대 셔플 −0.51 / −0.48), 그리고 EukProt v3 EP01124 motif2 8.1배 농축(406 vs 50.5). "
                           "출처: results/verified_numbers.json → phase1_recheck.", width=CONTENT_W))

    st.extend(h2("3.2 템플릿-프리 검증·체인 매핑"))
    st.append(P(
        "• <code>useStructureTemplate: false</code> 6/6 제출 작업; <b><code>templates/</code> 디렉터리 0</b>; <b>30/30 mmCIF에서 <code>_ma_template</code> 0행.</b><br/>"
        "• 체인 매핑 30/30 확인: 단일 체인 <b>A = 단백질</b>(P021970 3팔 507 aa; P027270 2팔 427 aa; P021970 domain-only 172 aa), CA 서열이 포장 입력과 동일, PAE 507×507 또는 "
        "427×427 / 172×172, 모든 토큰·원자 chain ID가 A.<br/>"
        "• 포장 입력은 각 실행의 <code>job_request.json</code>과 parse-동일(6/6); seed 93001–93007.<br/>"
        "• full-data PAE 행렬은 summary의 단일 체인 <code>chain_pair_pae_min</code>(대각)과 내부 일관.", "body"))

    st.extend(h2("3.3 P021970 3팔 사다리 — 순서는 배열 전역에, 국소 나선에는 아니다 (그림 2)"))
    t_lad = [
        ["지표 (각 5모델)", "<b>F</b> full apo · 93001", "<b>H</b> helix-swap · 93002", "<b>S</b> array-shuffle · 93003"],
        ["배열 pLDDT (잔기 평균)", f"<b>{R('p021970_full_apo','plddt_array')}</b>", f"<b>{R('p021970_helixswap','plddt_array')}</b>", f"<b>{R('p021970_arrayshuffle','plddt_array')}</b>"],
        ["배열 pLDDT 중앙값", R('p021970_full_apo', 'plddt_array_median'), R('p021970_helixswap', 'plddt_array_median'), R('p021970_arrayshuffle', 'plddt_array_median')],
        ["linker pLDDT", R('p021970_full_apo', 'plddt_linker'), R('p021970_helixswap', 'plddt_linker'), R('p021970_arrayshuffle', 'plddt_linker')],
        ["도메인 pLDDT (중앙값)", f"<b>{R('p021970_full_apo','plddt_domain')}</b> ({R('p021970_full_apo','plddt_domain_median')})", f"<b>{R('p021970_helixswap','plddt_domain')}</b> ({R('p021970_helixswap','plddt_domain_median')})", f"<b>{R('p021970_arrayshuffle','plddt_domain')}</b> ({R('p021970_arrayshuffle','plddt_domain_median')})"],
        ["단백질 전체 pLDDT", R('p021970_full_apo', 'plddt_all'), R('p021970_helixswap', 'plddt_all'), R('p021970_arrayshuffle', 'plddt_all')],
        ["<b>PAE 배열–배열 중앙값 (Å)</b>", f"<b>{R('p021970_full_apo','pae_arr_arr_median')}</b>", f"<b>{R('p021970_helixswap','pae_arr_arr_median')}</b>", f"<b>{R('p021970_arrayshuffle','pae_arr_arr_median')}</b>"],
        ["PAE 배열–배열 평균 (Å)", R('p021970_full_apo', 'pae_arr_arr_mean', '{:.1f}'), R('p021970_helixswap', 'pae_arr_arr_mean', '{:.1f}'), R('p021970_arrayshuffle', 'pae_arr_arr_mean', '{:.1f}')],
        ["<b>PAE 도메인–도메인 중앙값 (Å)</b>", f"<b>{R('p021970_full_apo','pae_dom_dom_median')}</b>", f"<b>{R('p021970_helixswap','pae_dom_dom_median')}</b>", f"<b>{R('p021970_arrayshuffle','pae_dom_dom_median')}</b>"],
        ["PAE 배열→도메인 중앙값 (Å)", R('p021970_full_apo', 'pae_arr_dom_median'), R('p021970_helixswap', 'pae_arr_dom_median'), R('p021970_arrayshuffle', 'pae_arr_dom_median')],
        ["pTM", R('p021970_full_apo', 'ptm'), R('p021970_helixswap', 'ptm'), R('p021970_arrayshuffle', 'ptm')],
        ["ranking_score", R('p021970_full_apo', 'ranking_score'), R('p021970_helixswap', 'ranking_score'), R('p021970_arrayshuffle', 'ranking_score')],
        ["fraction_disordered", R('p021970_full_apo', 'fraction_disordered'), R('p021970_helixswap', 'fraction_disordered'), R('p021970_arrayshuffle', 'fraction_disordered')],
        ["배열 회전반경 (Å)", R('p021970_full_apo', 'rg_array', '{:.1f}'), R('p021970_helixswap', 'rg_array', '{:.1f}'), R('p021970_arrayshuffle', 'rg_array', '{:.1f}')],
        ["배열 최대 Cα 폭 (Å)", R('p021970_full_apo', 'array_max_span', '{:.0f}'), R('p021970_helixswap', 'array_max_span', '{:.0f}'), R('p021970_arrayshuffle', 'array_max_span', '{:.0f}')],
        ["배열–도메인 Cα 접촉 &lt;8 Å", R('p021970_full_apo', 'array_domain_contacts_8A', '{:.0f}'), R('p021970_helixswap', 'array_domain_contacts_8A', '{:.0f}'), R('p021970_arrayshuffle', 'array_domain_contacts_8A', '{:.0f}')],
        ["배열–도메인 최소 Cα 거리 (Å)", R('p021970_full_apo', 'array_domain_min_CA', '{:.1f}'), R('p021970_helixswap', 'array_domain_min_CA', '{:.1f}'), R('p021970_arrayshuffle', 'array_domain_min_CA', '{:.1f}')],
        ["배열–도메인 최소 중원자 거리 (Å)", R('p021970_full_apo', 'array_domain_min_heavy'), R('p021970_helixswap', 'array_domain_min_heavy'), R('p021970_arrayshuffle', 'array_domain_min_heavy')],
    ]
    st.append(table_block(6, "P021970 3팔 요약 (각 5모델 범위; 전부 템플릿-프리)",
                          make_table(t_lad, [120, 128, 128, 127], font_size=6.1, leading=8.2)))
    st.append(P(
        "<b>완전 분리(5 vs 5; 분리 시 정확 양측 순열확률 2/252 = 0.00794).</b><br/>"
        "• <b>full apo vs helix-swap:</b> 배열 pLDDT는 분리되지 않음(" + R('p021970_full_apo', 'plddt_array') + " vs " + R('p021970_helixswap', 'plddt_array') +
        "; 25쌍 중 21쌍이 helix-swap 쪽); 도메인 pLDDT도 분리 안 됨(" + R('p021970_full_apo', 'plddt_domain') + " vs " + R('p021970_helixswap', 'plddt_domain') +
        "); 그러나 <b>PAE 배열–배열은 완전 분리</b>(" + R('p021970_full_apo', 'pae_arr_arr_median') + " vs " + R('p021970_helixswap', 'pae_arr_arr_median') +
        " Å; +5.4 Å; 30/30)이고 <b>linker pLDDT는 helix-swap에서 더 낮다</b>(" + R('p021970_full_apo', 'plddt_linker') + " vs " +
        R('p021970_helixswap', 'plddt_linker') + "; 30/30). 즉 20개 helix unit 순서를 바꿔도 국소 나선 신뢰도는 거의 그대로지만 전역 배열 자기정렬은 유의하게 나빠진다.<br/>"
        "• <b>full apo vs array-shuffle:</b> 배열 pLDDT(" + R('p021970_full_apo', 'plddt_array') + " vs " + R('p021970_arrayshuffle', 'plddt_array') +
        "; 평균 −27.7), linker pLDDT, 도메인 pLDDT, PAE 배열–배열(셔플에서 +7.7 Å 높음), PAE 도메인–도메인, 회전반경, 최대 Cα 폭에서 5/5 완전 분리. "
        "pTM은 분리 안 됨(" + R('p021970_full_apo', 'ptm') + " vs " + R('p021970_arrayshuffle', 'ptm') + ").<br/>"
        "• <b>helix-swap vs array-shuffle:</b> 배열 pLDDT, linker pLDDT, 도메인 pLDDT, PAE 배열–배열, PAE 도메인–도메인, 회전반경에서 5/5 완전 분리.", "body"))
    st.append(P(
        "<b>사다리 해석.</b> (i) 300-aa 배열의 잔기 수준 셔플은 접힘을 붕괴시키고(배열 pLDDT 46.5–47.9; 중앙값 45.9–47.5) 도메인(79.9–81.4)과 "
        "linker(67.4–69.7)도 낮춘다. (ii) 단위 순서 교환(같은 20 unit, 같은 조성)은 국소 나선을 유지하지만(pLDDT 75.3–75.8) 배열–배열 PAE를 "
        "5.4 Å 올리고 linker pLDDT를 약 1.3 낮춘다: 배열의 <b>전역 패킹</b>은 단위 순서에 의존한다 — 즉 배열은 일반적 소수성 반복 중합체가 아니라 "
        "서열 순서에 민감한 나선 조립체다. (iii) <b>full apo</b>에서조차 배열–배열 PAE 중앙값이 21.9–22.4 Å, pTM이 0.41–0.43(&lt;0.5)이므로 "
        "AF3는 <b>단단한 고신뢰 20-나선 솔레노이드를 만들지 못한다</b>. (iv) <code>WYR</code> 도메인은 모든 팔에서 견고하게 접히고(도메인 pLDDT "
        "85.9–87.3; 도메인–도메인 PAE 3.0–3.3 Å) 배열 위에 얹히지 않는다: 배열–도메인 PAE 중앙값 30.8–31.3 Å, Cα 접촉 &lt;8 Å 0–3"
        "(5모델 중 3모델 0), 최근접 배열–도메인 Cα 거리 " + R('p021970_full_apo', 'array_domain_min_CA', '{:.1f}') + " Å로 말단 주변이다.", "body"))
    st.append(figure_block(2, "fig2_3arm_plddt_and_pae_ladder.png",
                           "AF3 #93 — 6조건 × 5모델 = 30모델(템플릿-프리): P021970 3팔 사다리 + 독립 동족체 P027270 full apo·helix-swap. "
                           "(A) 배열 pLDDT, (B) 도메인 pLDDT, (C) PAE 배열–배열 중앙값, (D) PAE 도메인–도메인 중앙값, "
                           "(E) 잔기별 pLDDT 프로파일(P021970 3팔; 띠 = 5모델 최소–최대), (F) 배열 pLDDT 대 PAE 배열–배열 사다리 산점도(30모델). "
                           "출처: results/verified_numbers.json, results/residue_profiles.json.", width=CONTENT_W))

    st.extend(h2("3.4 독립 동족체 P027270 — full apo와 helix-swap(2호 동종체 순서 대조)"))
    t_p2 = [
        ["지표 (각 5모델)", "<b>P2</b> P027270 full apo · 93004", "<b>F</b> P021970 full apo · 93001"],
        ["배열 pLDDT (중앙값)", f"<b>{R('p027270_full_apo','plddt_array')}</b> ({R('p027270_full_apo','plddt_array_median')})", f"{R('p021970_full_apo','plddt_array')} ({R('p021970_full_apo','plddt_array_median')})"],
        ["linker pLDDT", f"<b>{R('p027270_full_apo','plddt_linker')}</b>", R('p021970_full_apo', 'plddt_linker')],
        ["도메인 pLDDT (중앙값)", f"{R('p027270_full_apo','plddt_domain')} ({R('p027270_full_apo','plddt_domain_median')})", f"{R('p021970_full_apo','plddt_domain')} ({R('p021970_full_apo','plddt_domain_median')})"],
        ["단백질 전체 pLDDT", R('p027270_full_apo', 'plddt_all'), R('p021970_full_apo', 'plddt_all')],
        ["<b>PAE 배열–배열 중앙값 (Å)</b>", f"<b>{R('p027270_full_apo','pae_arr_arr_median')} (5/5 동일)</b>", R('p021970_full_apo', 'pae_arr_arr_median')],
        ["PAE 도메인–도메인 중앙값 (Å)", R('p027270_full_apo', 'pae_dom_dom_median'), R('p021970_full_apo', 'pae_dom_dom_median')],
        ["PAE 배열→도메인 중앙값 (Å)", R('p027270_full_apo', 'pae_arr_dom_median'), R('p021970_full_apo', 'pae_arr_dom_median')],
        ["pTM", f"<b>{R('p027270_full_apo','ptm')}</b>", R('p021970_full_apo', 'ptm')],
        ["ranking_score", R('p027270_full_apo', 'ranking_score'), R('p021970_full_apo', 'ranking_score')],
        ["fraction_disordered", R('p027270_full_apo', 'fraction_disordered'), R('p021970_full_apo', 'fraction_disordered')],
        ["배열 회전반경 (Å)", R('p027270_full_apo', 'rg_array', '{:.1f}'), R('p021970_full_apo', 'rg_array', '{:.1f}')],
        ["배열 최대 Cα 폭 (Å)", R('p027270_full_apo', 'array_max_span', '{:.0f}'), R('p021970_full_apo', 'array_max_span', '{:.0f}')],
        ["배열–도메인 Cα 접촉 &lt;8 Å", R('p027270_full_apo', 'array_domain_contacts_8A', '{:.0f}'), R('p021970_full_apo', 'array_domain_contacts_8A', '{:.0f}')],
        ["배열–도메인 최소 Cα 거리 (Å)", R('p027270_full_apo', 'array_domain_min_CA', '{:.1f}'), R('p021970_full_apo', 'array_domain_min_CA', '{:.1f}')],
        ["배열–도메인 최소 중원자 거리 (Å)", R('p027270_full_apo', 'array_domain_min_heavy'), R('p021970_full_apo', 'array_domain_min_heavy')],
    ]
    st.append(table_block(7, "P027270 full-apo 요약(seed 93004, 427 aa, 5모델) 대 P021970 full apo",
                          make_table(t_p2, [127, 190, 186], font_size=6.2, leading=8.3)))
    st.append(P(
        "표 7의 8개 비교 전부가 5/5 완전 분리된다: P027270은 배열 pLDDT(평균 +8.5), linker pLDDT, pTM, ranking_score, 도메인 pLDDT 중앙값이 더 높고 "
        "<b>배열–배열 PAE가 훨씬 낮다(12.70 vs 21.9–22.4 Å; −9.5 Å)</b>; P021970은 도메인 pLDDT 평균(85.9–87.3 vs 81.7–82.2)이 더 높고 "
        "도메인–도메인 PAE도 더 낮다(3.0–3.3 vs 4.0 Å). P027270 배열은 더 짧지만(13 unit, 195 aa; Rg 39.8–40.9 Å vs 53.3–59.4 Å) "
        "5/5 모델에서 12.70 Å라는 <b>P021970보다 훨씬 강한 자기정렬 배열 신호</b>를 준다. N-말단 두 단위는 덜 확신된다(단위 1 = 49.3, 단위 2 = 72.4, "
        "단위 3–13 = 81.3–88.9 평균 pLDDT). P027270의 배열–도메인 PAE는 29.4–29.5 Å, Cα 접촉은 5/5 모델 0으로 그 도메인도 배열 위에 도킹하지 않는다.", "body"))
    t_p2h = [
        ["지표 (각 5모델)", "<b>P2H</b> P027270 helix-swap · 93005", "<b>P2</b> P027270 full apo · 93004"],
        ["배열 pLDDT (중앙값)", f"<b>{R('p027270_helixswap','plddt_array')}</b> ({R('p027270_helixswap','plddt_array_median')})", f"<b>{R('p027270_full_apo','plddt_array')}</b> ({R('p027270_full_apo','plddt_array_median')})"],
        ["linker pLDDT", R('p027270_helixswap', 'plddt_linker'), R('p027270_full_apo', 'plddt_linker')],
        ["도메인 pLDDT (중앙값)", f"{R('p027270_helixswap','plddt_domain')} ({R('p027270_helixswap','plddt_domain_median')})", f"{R('p027270_full_apo','plddt_domain')} ({R('p027270_full_apo','plddt_domain_median')})"],
        ["<b>PAE 배열–배열 중앙값 (Å)</b>", f"<b>{R('p027270_helixswap','pae_arr_arr_median')}</b>", f"<b>{R('p027270_full_apo','pae_arr_arr_median')}</b>"],
        ["PAE 도메인–도메인 중앙값 (Å)", R('p027270_helixswap', 'pae_dom_dom_median'), R('p027270_full_apo', 'pae_dom_dom_median')],
        ["PAE 배열→도메인 중앙값 (Å)", R('p027270_helixswap', 'pae_arr_dom_median'), R('p027270_full_apo', 'pae_arr_dom_median')],
        ["pTM", R('p027270_helixswap', 'ptm'), R('p027270_full_apo', 'ptm')],
        ["ranking_score", R('p027270_helixswap', 'ranking_score'), R('p027270_full_apo', 'ranking_score')],
        ["fraction_disordered", R('p027270_helixswap', 'fraction_disordered'), R('p027270_full_apo', 'fraction_disordered')],
        ["배열 회전반경 (Å)", R('p027270_helixswap', 'rg_array', '{:.1f}'), R('p027270_full_apo', 'rg_array', '{:.1f}')],
        ["배열 최대 Cα 폭 (Å)", R('p027270_helixswap', 'array_max_span', '{:.0f}'), R('p027270_full_apo', 'array_max_span', '{:.0f}')],
        ["배열–도메인 Cα 접촉 &lt;8 Å", R('p027270_helixswap', 'array_domain_contacts_8A', '{:.0f}'), R('p027270_full_apo', 'array_domain_contacts_8A', '{:.0f}')],
        ["배열–도메인 최소 Cα 거리 (Å)", R('p027270_helixswap', 'array_domain_min_CA', '{:.1f}'), R('p027270_full_apo', 'array_domain_min_CA', '{:.1f}')],
    ]
    st.append(table_block("7b", "P027270 helix-swap(seed 93005) 대 P027270 full apo(seed 93004) — 2호 동종체 순서 대조",
                          make_table(t_p2h, [127, 190, 186], font_size=6.2, leading=8.3)))
    st.append(P(
        "<b>2호 동종체 순서 대조 — PAE 효과 재현.</b> P027270의 13개 helix unit 순서를 바꾸면(unit multiset·조성 동일; 배열 195 위치 중 140곳 상이) "
        "배열 pLDDT는 여전히 높지만(full apo 82.63–83.68 → 79.51–80.09; −3.5, 5/5 분리) <b>PAE 배열–배열이 12.70 → 21.30–21.50 Å로 "
        "+8.6–8.8 Å 상승해 5/5 완전 분리</b>된다. linker pLDDT는 내려가고(79.99–80.42 → 78.63–79.42; 5/5), 도메인 pLDDT는 오히려 조금 높고"
        "(82.61–83.28 vs 81.71–82.18; 5/5) 도메인–도메인 PAE도 조금 낮다(3.40–3.50 vs 4.00 Å; 5/5) — 도메인 접힘은 배열 순서와 무관하다. "
        "pTM(0.50)·ranking(0.57–0.62)·회전반경은 분리되지 않는다. 배열–도메인 Cα 접촉은 0/5, 최소 Cα 13.5–20.7 Å로 도메인은 여전히 미도킹이다. "
        "<b>helix-unit 순서에 따른 배열 자기정렬 민감도는 2/2 독립 동족체에서 재현된다(P021970 +5.4 Å; P027270 +8.6–8.8 Å; 둘 다 5/5 분리).</b>", "body"))

    st.extend(h2("3.5 P021970 domain-only — 반복 배열·linker가 WYR 도메인을 간접 안정화 (그림 4)"))
    t_do = [
        ["지표 (각 5모델)", "<b>DO</b> P021970 domain-only · 93007", "<b>F</b> 도메인 블록(335–507) in P021970 full apo · 93001"],
        ["도메인 pLDDT (중앙값)", f"<b>{R('p021970_domain_only','plddt_domain')}</b> ({R('p021970_domain_only','plddt_domain_median')})", f"<b>{R('p021970_full_apo','plddt_domain')}</b> ({R('p021970_full_apo','plddt_domain_median')})"],
        ["단백질 전체 pLDDT", R('p021970_domain_only', 'plddt_all'), R('p021970_full_apo', 'plddt_all')],
        ["<b>PAE 도메인–도메인 중앙값 (Å)</b>", f"<b>{R('p021970_domain_only','pae_dom_dom_median')}</b>", f"<b>{R('p021970_full_apo','pae_dom_dom_median')}</b>"],
        ["PAE 도메인–도메인 평균 (Å)", R('p021970_domain_only', 'pae_dom_dom_mean', '{:.1f}'), R('p021970_full_apo', 'pae_dom_dom_mean', '{:.1f}')],
        ["pTM", f"<b>{R('p021970_domain_only','ptm')}</b>", R('p021970_full_apo', 'ptm')],
        ["ranking_score", f"<b>{R('p021970_domain_only','ranking_score')}</b>", R('p021970_full_apo', 'ranking_score')],
        ["fraction_disordered", R('p021970_domain_only', 'fraction_disordered'), R('p021970_full_apo', 'fraction_disordered')],
        ["도메인 회전반경 (Å)", R('p021970_domain_only', 'rg_domain', '{:.2f}'), R('p021970_full_apo', 'rg_domain', '{:.2f}')],
    ]
    st.append(table_block("7c", "P021970 domain-only(seed 93007, 172 aa, 5모델) 대 전장 P021970 안의 같은 WYR 도메인(seed 93001)",
                          make_table(t_do, [127, 190, 186], font_size=6.2, leading=8.3)))
    st.append(P(
        "domain-only 구성(P021970 잔기 336–507, <code>WYR</code>로 시작)은 <b>단독으로도 높은 신뢰도로 접힌다</b>: pTM 0.70–0.73, ranking 0.71–0.74, "
        "fraction_disordered 0.01–0.05, 도메인 pLDDT 81.19–82.08(중앙값 86.16–87.07), PAE 도메인–도메인 중앙값 7.50–8.40 Å. 전장 P021970 안의 같은 WYR 도메인과 "
        "비교하면 단독 도메인은 <b>pLDDT가 −5.2 낮고(평균 81.49 vs 86.70; 5/5 분리) 도메인–도메인 PAE는 4.5–5.4 Å 느슨하다(7.50–8.40 vs 3.00–3.30 Å; 5/5 분리)</b>. "
        "반면 pTM·ranking_score는 훨씬 높다(0.70–0.73 vs 0.41–0.43) — 유연한 배열 없이 단일 도메인만 내부 조밀하게 패킹되기 때문이다. 단독 도메인은 "
        "<b>array-shuffle</b> 팔 안의 도메인(79.92–81.44; 분리 안 됨; 교차쌍 20/25가 domain-only 우위)과 P027270 full-apo 도메인(81.71–82.18; 분리 안 됨)과 통계적으로 같고, "
        "P027270 helix-swap 도메인(82.61–83.28; 5/5 분리)보다는 약간 낮다. <b>해석:</b> 원래의 15-aa 반복 배열과 linker는 WYR 도메인에 <b>~+5 pLDDT·~5 Å 더 단단한 "
        "도메인–도메인 PAE의 간접 안정화</b>를 준다(linker tether/배제 부피 등). 도메인은 배열 없이도 접히지만, 배열과 함께일 때 더 잘 접히며 — 배열을 파괴하면"
        "(array-shuffle) 도메인은 단독 도메인 수준으로 내려간다.", "body"))
    st.append(figure_block(4, "fig4_domain_only_stabilization.png",
                           "AF3 #93 — P021970 domain-only(172 aa, seed 93007, 5모델)와 전장 팔 안의 같은 WYR 도메인 비교(30모델). "
                           "(A) 조건별 도메인 pLDDT, (B) PAE 도메인–도메인 중앙값, (C) pTM, (D) 도메인 pLDDT 대 PAE 도메인–도메인 산점도(30모델). "
                           "단독: pTM 0.70–0.73 · pLDDT 81.19–82.08 · PAE 7.50–8.40 Å vs 전장 85.88–87.31 · 3.00–3.30 Å. 출처: results/verified_numbers.json.",
                           width=CONTENT_W))
    st.extend(h2("3.6 ranking_score disorder 함정 — 붕괴한 array-shuffle m0–m2가 full-apo와 P027270을 역전 (그림 3)"))
    t_rank = [["조건", "모델", "pTM", "frac_disord", "ranking", "pTM+0.5×fd", "잔차", "배열 pLDDT"]]
    for r in TRAP["per_model"]:
        pa_s = "—" if r["plddt_array"] is None else f"{r['plddt_array']:.2f}"
        t_rank.append([SHORT_KO[r["key"]], f"m{r['model']}", f"{r['ptm']:.2f}", f"{r['fraction_disordered']:.2f}",
                       f"<b>{r['ranking_score']:.2f}</b>", f"{r['predicted_ptm_plus_half_fd']:.3f}",
                       f"{r['residual']:+.3f}", pa_s])
    st.extend(table_split(8, "모델별 ranking 분해(30모델 전수; results/verified_numbers.json → ranking_trap.per_model)",
                          make_table(t_rank, [82, 26, 36, 56, 58, 66, 46, 64], font_size=6.1, leading=8.0,
                                     aligns=[None, None, "r", "r", "r", "r", "r", "r"])))
    st.append(P(
        "<b>단일 체인 AF3 <code>ranking_score</code> = pTM + 0.5 × fraction_disordered − 100 × has_clash.</b> 30모델에서 이 공식이 summary "
        "ranking_score를 최대 |잔차| 0.01(summary 2자리 반올림)로 재현하고, 30모델 전부 has_clash = 0.0이다. disorder 항은 최대 0.23점을 "
        "더한다: array-shuffle <b>m0–m2</b>는 fraction_disordered <b>0.43–0.46</b>, ranking_score <b>0.62–0.63</b>으로 "
        "<b>P021970 full-apo 5모델(0.54–0.56)과 P027270 full-apo 5모델(0.57–0.61) 모두보다 높고</b>, <b>m0(0.63)은 P027270 helix-swap 5모델(0.57–0.62)도 앞선다</b> "
        "— 그런데 배열 pLDDT는 <b>46.5–47.3</b> 대 73.8–75.7(P021970 full), 82.6–83.7(P027270 full apo), 79.5–80.1(P027270 helix-swap)이다. "
        "같은 조건이 fraction_disordered에서 이봉분포를 보인다: m0–m2 0.43–0.46 vs m3–m4 0.23/0.18(ranking 0.52/0.49). 30모델에서 ranking_score와 "
        "fraction_disordered의 Pearson 상관은 −0.47인데, 이는 잘 접힌 domain-only 팔이 낮은 disorder·높은 ranking(fd 0.01–0.05; ranking 0.71–0.74; pTM 0.70–0.73)에 있기 때문이며 "
        "역전에 포함되지 않는다; 배열을 가진 25모델만 보면 ranking_score와 배열 pLDDT의 상관은 −0.02이다: 원시 ranking은 접힘 타당성 지표가 아니다. "
        "조건 평균: ranking <b>0.724(P021970 domain-only) &gt; 0.590(P027270 helix-swap) ≈ 0.586(P027270 full) &gt; 0.576(array-shuffle) &gt; 0.552(P021970 full apo) &gt; 0.526(P021970 helix-swap)</b>"
        "인데, 평균 배열 pLDDT는 <b>83.3(P027270 full) &gt; 79.9(P027270 helix-swap) &gt; 75.6(P021970 helix-swap) &gt; 74.7(P021970 full apo) &gt; 47.1(array-shuffle)</b>이다(domain-only는 배열 없음). "
        "<b>disorder 함량이 다른 단일 체인 모델을 비교할 때는 원시 ranking_score가 아니라 영역 pLDDT와 블록 PAE를 사용해야 한다.</b>", "body"))
    st.append(figure_block(3, "fig3_ranking_score_disorder_trap.png",
                           "AF3 #93 — ranking_score disorder 함정: 붕괴한 array-shuffle m0–m2가 0.62–0.63으로 full-apo(0.54–0.56)와 "
                           "P027270 full-apo(0.57–0.61)를 앞선다(m0 0.63은 P027270 helix-swap 0.57–0.62도 앞섬). (A) fraction_disordered 대 ranking_score(공식선 pTM+0.5×fd), "
                           "(B) 배열 pLDDT 대 ranking_score(역전 화살표), (C) 모델별 pTM + disorder 보너스 분해, (D) 조건 평균 ranking_score 대 평균 배열 pLDDT. "
                           "출처: results/verified_numbers.json → ranking_trap.",
                           width=CONTENT_W))

    st.extend(h2("3.7 clash 감사·구조 기하"))
    t_cl = [
        ["항목", "이번 #93 (30모델)", "대조: #202 (35모델)"],
        ["<code>has_clash = 0.0</code> 모델", f"<b>{CL['n_models_has_clash_0']}/{CL['n_models_total']}</b>", "35/35"],
        ["비결합 중원자쌍 &lt;2.0 Å", f"<b>{CL['total_nonlocal_sub2A_pairs']}쌍 ({CL['n_models_with_nonlocal_sub2A_pairs']}모델)</b>", "117쌍 · 29/35 모델"],
        ["최소 비결합 중원자 거리 (Å)", f"<b>{CL['nonlocal_min_heavy_range'][0]:.2f}–{CL['nonlocal_min_heavy_range'][1]:.2f}</b>", "0.59"],
        ["배열–도메인 Cα 접촉 &lt;8 Å", "F 0–3; H·S·P2·P2H 0; DO 해당 없음", "—"],
    ]
    st.append(table_block(9, "clash 감사 — has_clash 플래그와 비결합 중원자 겹침(30모델 전수)",
                          make_table(t_cl, [140, 190, 173], font_size=6.5, leading=8.8)))
    st.append(P(
        "<code>has_clash = 0.0</code>이 30/30 모델이고, 이번에는 플래그가 좌표와 일치한다: 비결합 중원자쌍(<code>|서열 번호 차| ≥ 2</code>) &lt;2.0 Å "
        "<b>0쌍</b>, 최소 거리 <b>2.08–2.53 Å</b>. 이는 #202(35/35 has_clash 0.0인데 29/35 모델이 &lt;2.0 Å 중원자 접촉; 최소 0.59 Å)와 대조된다. "
        "배열 회전반경과 최대 Cα 폭이 사다리를 따라간다: P021970 full apo 53.3–59.4 Å / 181–205 Å; helix-swap 47.4–59.8 Å / 159–197 Å; "
        "array-shuffle 35.0–42.0 Å / 119–145 Å; P027270 full apo 39.8–40.9 Å / 122–128 Å; P027270 helix-swap 40.4–43.1 Å / 134–147 Å. "
        "P021970 full-apo 배열은 배열 내 Cα 접촉 &lt;8 Å"
        "(|i−j| ≥ 4)이 250–257개인데 array-shuffle에서는 265–300개로, 붕괴를 반영한다. 배열 위에 도킹한 도메인을 가진 모델은 없다"
        "(Cα 접촉 &lt;8 Å: P021970 full apo 0–3, 나머지 4조건 0; domain-only는 배열 없음; 배열–도메인 PAE 29.4–31.5 Å).", "body"))

    st.extend(h2("3.8 AF3로 시험하지 못한 것"))
    st.append(P(
        "주장의 표적 결합 부분은 공개 데이터로 시험할 수 없다. 16–18 nt 상류 표적 서열, 408 확정 편집부위, 추가 129부위, 62.7 kb 미토게놈"
        "(SRR38145046), 친척 MAG 단백질(421 단백질 / 815 부위), 116 / 1,025 단백질 목록은 비공개다(1단계 보고 §3.5). 우리는 표적 RNA나 "
        "dsDNA, shifted-site 대조, 인식코드 모델을 <b>만들지 않았다</b>; 그런 표적을 붙인 AF3 작업은 지어낸 입력이 된다. 여기 6조건은 "
        "배열과 도메인의 <b>구조적 타당성</b>만 시험한다.", "body"))

    # ================= Ⅳ. 논의 =================
    st.extend(h1("Ⅳ", "논의 — AF3가 지지하는 것과 지지하지 않는 것"))
    st.append(P(
        "<b>1. 지지 — 서열 순서에 민감한 15-aa 나선 배열(2/2 동족체 재현).</b> P021970 배열은 중간 신뢰도로 접히고(배열 pLDDT 73.78–75.66) 조성이 같은 "
        "잔기 셔플에서 붕괴한다(46.49–47.86; 5/5 분리). 20개 15-aa 단위의 순서 교환은 국소 나선 신뢰도를 그대로 두지만(75.30–75.81; 분리 안 됨) "
        "배열–배열 PAE를 5.4 Å 악화(21.9–22.4 → 27.3–27.9 Å; 5/5 분리)시키고 linker pLDDT를 낮춘다: 배열은 일반적 소수성 반복 중합체가 아니다. "
        "독립 동족체 P027270은 두 모듈 구조를 재현하고 훨씬 강한 배열 자기정렬을 보이며(배열 pLDDT 82.63–83.68; PAE 배열–배열 12.70 Å, 5/5), "
        "그 helix-swap 대조는 <b>PAE 순서 민감도를 재현한다(12.70 → 21.30–21.50 Å, +8.6–8.8 Å, 5/5 분리)</b> — 배열 pLDDT는 79.51–80.09로 높게 유지.", "body"))
    st.append(P(
        "<b>2. 지지 — 독립적으로 접히는 WYR 뉴클레아제 유사 도메인; 배열/linker의 간접 안정화.</b> 172/173-aa 도메인은 P021970에서 높은 신뢰도로 접히고"
        "(도메인 pLDDT 85.88–87.31; 중앙값 89.28–90.59; 도메인–도메인 PAE 3.00–3.30 Å), P027270에서도 그렇다(full apo 81.71–82.18, 중앙값 "
        "88.43–88.63, PAE 4.00 Å; helix-swap 82.61–83.28, 중앙값 89.00–89.53, PAE 3.40–3.50 Å). 배열 셔플에도 견디지만(79.92–81.44) 약 5.9점 떨어진다. "
        "<b>domain-only 구성(잔기 336–507, 172 aa)</b>은 단독으로도 높은 신뢰도로 접히지만(pTM 0.70–0.73; 도메인 pLDDT 81.19–82.08), 전장 도메인보다 "
        "<b>pLDDT −5.2·도메인–도메인 PAE 7.50–8.40 vs 3.00–3.30 Å</b>(둘 다 5/5 분리)로 array-shuffle 도메인(분리 안 됨) 수준이다. 즉 원래 배열+linker가 "
        "WYR 도메인을 도킹 없이도 <b>간접적으로 안정화</b>(~+5 pLDDT, ~5 Å)한다.", "body"))
    st.append(P(
        "<b>3. 지지되지 않음 — 단단한 20-나선 솔레노이드와 도킹된 도메인–배열 복합체.</b> full-apo에서조차 배열–배열 PAE 중앙값이 "
        "21.9–22.4 Å, pTM이 0.41–0.43(접힘 지표 0.5 미만)이다; 배열–도메인 PAE는 30.8–31.3 Å, Cα 접촉 &lt;8 Å는 0–3(5모델 중 3모델 0; "
        "최근접 Cα " + R('p021970_full_apo', 'array_domain_min_CA', '{:.1f}') + " Å). 도메인은 34-aa linker로만 연결된 별개 모듈이고, 30모델 어디에서도 "
        "AF3는 도메인을 배열 위에 놓지 않는다. 표적 결합 상태에서 도메인이 배열 위에 도킹할지는 열려 있다.", "body"))
    st.append(P(
        "<b>4. 시험 안 됨 — 표적 결합·RNA 대 dsDNA·shifted-site·인식코드.</b> 표적 서열은 비공개다. 결합·친화도·편집·촉매에 대한 주장은 하지 않는다.", "body"))
    st.append(P(
        "<b>5. <code>ranking_score</code> 함정.</b> AF3 단일 체인 ranking은 0.5 × fraction_disordered를 더하므로, disorder가 43–46%로 많은 붕괴 모델이 "
        "disorder가 적은 더 잘 접힌 모델을 앞선다. 30모델에서 붕괴한 array-shuffle m0–m2(ranking 0.62–0.63; 배열 pLDDT 46.5–47.3)가 P021970 "
        "full-apo 5모델(0.54–0.56)과 P027270 full-apo 5모델(0.57–0.61; 배열 pLDDT 82.6–83.7) 모두를 앞선다; 이보다 위에는 정말 잘 접힌 "
        "domain-only(0.71–0.74)만 있다. #93에만 국한된 문제가 아니다: disorder가 많은 비교는 원시 ranking_score 대신 영역 pLDDT와 블록 PAE를 보고해야 한다.", "body"))
    st.append(P(
        "<b>6. 주장을 진전시킬 것:</b> (i) 408 편집부위·62.7 kb 미토게놈·인식코드 모델 공개; (ii) 16–18 nt 표적 RNA·dsDNA와 2–3 nt shifted 대조를 붙인 "
        "AF3 작업(공개 없이는 불가); (iii) 조건당 여러 seed와 추가 동족체(helix-swap PAE 효과는 2/2 동족체에서 재현); (iv) P027270 domain-only와 linker 절단 구성으로 "
        "간접 안정화 해부; (v) 생화학 결합·편집 검정. AF3는 친화도도 촉매도 주지 않는다.", "body"))

    # ================= Ⅴ. 한계 =================
    st.extend(h1("Ⅴ", "한계와 정직한 범위"))
    st.append(P(
        "1. <b>습식 실험·화학 없음.</b> AF3 신뢰도 지표는 친화도가 아니다; 결합·편집·절단·촉매를 시험하지 않았다.<br/>"
        "2. <b>단백질 2개(P021970·P027270)+domain-only 구성·조건당 seed 1개.</b> 조건당 5모델은 seed(93001–93005, 93007)를 공유하는 의사반복이며 독립 seed나 생물학적 반복이 아니다. "
        "정확 순열확률(2/252)은 교환가능성 가정에서, 그리고 범위가 완전 분리일 때만 성립한다.<br/>"
        "3. <b>표적 서열 비공개.</b> 16–18 nt 상류 표적, 408 편집부위, 추가 129부위, 62.7 kb 미토게놈이 비공개이므로 RNA 대 dsDNA, "
        "shifted-site, 인식코드 시험이 불가능했고 표적을 지어내지 않았다.<br/>"
        "4. <b>P021970 배열 신뢰도는 중간.</b> full apo에서조차 배열–배열 PAE 중앙값 21.9–22.4 Å, pTM 0.41–0.43으로 고정된 단단한 20-나선 "
        "솔레노이드는 성립하지 않는다; 도메인은 배열 위에 도킹하지 않는다(배열–도메인 PAE 30.8–31.3 Å; Cα 접촉 0–3). 강한 배열 자기정렬은 "
        "독립 동족체 P027270(PAE 12.70 Å; helix-swap은 21.3–21.5 Å로 회귀)에만 있다. 단독 domain-only 도메인은 pTM 0.70–0.73으로 자신있게 접히지만 "
        "pLDDT·도메인 PAE는 전장보다 낮으며, +5.2 pLDDT가 배열 때문인지 linker 때문인지는 해부하지 않았다.<br/>"
        "5. <b>영역 블록은 1-based 포함</b>(P021970 배열 1–300 / linker 301–334 / 도메인 335–507; P027270 배열 3–198 / linker 199–235 / "
        "도메인 236–427; P021970 domain-only 1–172 = 잔기 336–507). 서열 정의 단위는 2–301(P021970)과 3–197(P027270)을 덮으며, 한 잔기 경계 차이는 배열 pLDDT 평균을 ≤0.15 바꾸고 "
        "결론을 바꾸지 않는다.<br/>"
        "6. <b>EukProt EP01124는 단일 run Trinity 조립</b>(SRR5396453)으로 isoform/fragment가 있다(406 motif2 단백질 = 247 Trinity 유전자). "
        "P021970은 Ribeiro 2020 독립 ORF <code>Contig_6905</code>와 100% 동일해 서열이 교차 검증되지만, P027270에는 이 패키지에 기록된 "
        "독립 조립 교차 확인이 없다.<br/>"
        "7. <b>1단계 재점검 뉘앙스.</b> pooled 조성에서 독립 계산한 motif2 기대값은 50.52 부위(8.08배)로 1단계 보고의 50.7(8.0배)과 다르다. "
        "1단계의 '0이 아닌 BLOSUM62 위상은 ≤ +1.7' 표현은 정정한다: offset 4(+3.21)와 offset 5(+2.21)도 양수다; 지배 위상(+4.21)과 셔플 "
        "대조(−0.51)가 15-aa 주기성을 확인한다.<br/>"
        "8. <b>ranking_score 분해는 공개된 AF3 공식</b>(단일 체인: ranking = pTM + 0.5 × fraction_disordered − 100 × has_clash, "
        "<code>confidences.py</code>)을 사용했고 summary 값은 2자리 반올림(최대 |잔차| 0.01)이다.<br/>"
        "9. <b>'선행 감사 0팀'은 범위 한정</b>이다: 2026-12-28 검색한 공개 인덱스(DataCite, GitHub 저장소·이슈, Europe PMC, OpenAlex, Crossref, "
        "리더보드 2곳, 웹; Zenodo API는 HTTP 403이라 DataCite로 대체)에 한정하며 우선권 주장이 아니다.<br/>"
        "10. <b>AF3 원시 출력은 재배포하지 않는다</b>(AlphaFold Server Output Terms of Use); 파생 수치만 <code>results/</code>에 있다.", "body"))

    # ================= Ⅵ. 데이터 =================
    st.extend(h1("Ⅵ", "데이터·코드 가용성"))
    st.append(P(
        "• <b>단일 파생 수치 파일:</b> <code>results/verified_numbers.json</code> — 30모델 행, 조건별 범위·평균, 70개 쌍별 비교, ranking_score 함정 분석, "
        "clash 감사, Phase-1 재점검, helix-window pLDDT, 경계 민감도.<br/>"
        "• <b>표:</b> <code>results/models_30.csv</code>(30행), <code>results/comparisons.csv</code>, <code>results/phase1_recheck.json</code>, "
        "<code>results/residue_profiles.json</code>, <code>results/sha256_manifest.txt</code>.<br/>"
        "• <b>스크립트:</b> <code>scripts/01_analyze_af3_30models.py</code>(재계산; <code>--af3-root</code>로 원시 AF3 출력 경로 지정), "
        "<code>scripts/02_make_fig1_periodicity_architecture.py</code>, <code>scripts/03_make_fig2_ladder.py</code>, "
        "<code>scripts/04_make_fig3_ranking_trap.py</code>, <code>scripts/04b_make_fig4_domain_only.py</code>, <code>scripts/05_write_manuscript_md.py</code>, <code>scripts/06_build_ko_pdf.py</code>, "
        "<code>scripts/07_verify_package.py</code>, <code>scripts/README.md</code>.<br/>"
        "• <b>입력:</b> <code>inputs/</code> — 제출 AF3 작업 요청 JSON 6종(P021970 full apo, helix-swap, array-shuffle, domain-only; P027270 full apo, helix-swap), "
        "<code>CONJ93_representatives.fasta</code>, <code>README_inputs.md</code>.<br/>"
        "• <b>그림:</b> <code>figures/fig1_periodicity_and_architecture.{png,pdf}</code>, <code>figures/fig2_3arm_plddt_and_pae_ladder.{png,pdf}</code>, "
        "<code>figures/fig3_ranking_score_disorder_trap.{png,pdf}</code>, <code>figures/fig4_domain_only_stabilization.{png,pdf}</code>(300 dpi PNG + 벡터 PDF).<br/>"
        "• <b>1단계 보고서:</b> <code>docs/phase1-audit-2026-12-28.md</code>; <b>약관:</b> <code>terms_of_use.md</code>.", "body"))

    # ================= Ⅶ. 참고문헌 =================
    st.extend(h1("Ⅶ", "참고문헌"))
    refs = [
        "[1] Anthropic — <i>Claude Conjectures — Conjecture #93: Helical-repeat proteins of some testate amoebae may mark sites where editing adds adenosines to mitochondrial RNA</i>, Version 1, 17 Dec 2026, <code>conjectures.claude.com/genome-gazing/93</code> (status conjecture/Open; content_sha256 <code>15046e6a66e90ce663ce717923eee8cf71f60970213826a82d094e97558aee7f</code>).",
        "[2] Abramson, J. et al. — <i>Accurate structure prediction of biomolecular interactions with AlphaFold 3</i>, Nature <b>630</b>, 493–500 (2024), doi:10.1038/s41586-024-07487-w.",
        "[3] Google DeepMind — <i>AlphaFold 3</i> source code, <code>src/alphafold3/model/confidences.py</code> (<code>_IPTM_WEIGHT = 0.8</code>, <code>_FRACTION_DISORDERED_WEIGHT = 0.5</code>, <code>_CLASH_PENALIZATION_WEIGHT = 100.0</code>; single-chain <code>ranking_score = pTM + 0.5 × fraction_disordered − 100 × has_clash</code>), github.com/google-deepmind/alphafold3; <i>AlphaFold Server Output Terms of Use</i>, alphafoldserver.com/output-terms (<code>terms_of_use.md</code>).",
        "[4] Richter, D., Berney, C., Strassert, J., Poh, Y.-P., Herman, E.K., Muñoz-Gómez, S.A., Wideman, J.G., Burki, F., de Vargas, C. — <i>EukProt: a database of genome-scale predicted proteins across the diversity of eukaryotes</i>, PeerJ (2022), doi:10.7717/peerj.14031; EukProt v3 dataset (22 Nov 2021), Figshare doi:10.6084/m9.figshare.12417881.v3 (article 12417881; <code>EukProt_proteins.v03.2021_11_22.tgz</code>; <code>EP01124_Arcella_intermedia</code> from SRR5396453 / PRJNA380424).",
        "[5] Ribeiro, G.M., Porfírio-Sousa, A.L., Maurer-Alcalá, X.X., Katz, L.A., Lahr, D.J.G. — <i>De novo sequencing, assembly, and annotation of the transcriptome for the free-living testate amoeba Arcella intermedia</i>, J. Eukaryot. Microbiol. <b>67</b>(3), 383–392 (2020), doi:10.1111/jeu.12788, PMID 31971327; data repository GiuliaRibeiro/Denovo_transcriptome_Arcella.",
        "[6] Gilboda (@gilboda1) — <i>Claude Conjecture #93 — 유각 아메바의 helical-repeat 단백질이 미토콘드리아 RNA 편집(아데노신 삽입) 부위를 표지한다? · 1단계 정밀 해부 및 AF3 준비</i>, Phase 1 감사 보고서, 2026-12-28 14:16 KST (패키지 <code>docs/phase1-audit-2026-12-28.md</code>).",
        "[7] Gilboda (@gilboda1), Ph.D. — <i>Independent Computational Auditing of AI-Generated Biological Conjectures: A 13-Preprint Protocol, Failure-Mode Taxonomy, and Corpus</i>, Version 1.0.0, 2026-12-28, Zenodo, doi:10.5281/zenodo.25705162 (동반 방법론 프리프린트; 상호 참조).",
        "[8] NCBI SRA/ENA — SRR5396453 (PRJNA380424), PRJNA515423 (TSA GIBP01), SRR38145046 (미토게놈 원천; 조립체로 공개되지 않음) — 2026-12-28 1단계 보고 스냅샷.",
    ]
    for r in refs:
        st.append(P(r, "ref"))
    st.append(Spacer(1, 6))

    # ================= 부록 A =================
    st.extend(h1("부록 A", "30모델 전체 표 (모든 값: results/verified_numbers.json → models)"))
    SK = {"p021970_full_apo": "F", "p021970_helixswap": "H", "p021970_arrayshuffle": "S", "p027270_full_apo": "P2",
          "p027270_helixswap": "P2H", "p021970_domain_only": "DO"}
    def _fm(v, fmt):
        return "—" if v is None else fmt.format(v)
    rows = [["키", "모델", "seed", "pTM", "ranking", "frac<br/>disord", "배열<br/>pLDDT", "linker<br/>pLDDT", "도메인<br/>pLDDT", "도메인<br/>중앙값", "PAE<br/>arr–arr", "PAE<br/>dom–dom", "PAE<br/>arr–dom", "Rg arr<br/>(Å)", "최대폭<br/>(Å)", "&lt;2 Å<br/>쌍", "최소<br/>(Å)"]]
    for m in MODELS:
        rows.append([f"<b>{SK[m['key']]}</b>", f"m{m['model']}", m["seed"], f"{m['ptm']:.2f}", f"{m['ranking_score']:.2f}",
                     f"{m['fraction_disordered']:.2f}", _fm(m['plddt_array'], '{:.2f}'), _fm(m['plddt_linker'], '{:.2f}'),
                     f"{m['plddt_domain']:.2f}", f"{m['plddt_domain_median']:.2f}", _fm(m['pae_arr_arr_median'], '{:.2f}'),
                     f"{m['pae_dom_dom_median']:.2f}", _fm(m['pae_arr_dom_median'], '{:.2f}'), _fm(m['rg_array'], '{:.1f}'),
                     _fm(m['array_max_span'], '{:.1f}'), f"{int(m['nonlocal_sub2_pairs'])}", f"{m['nonlocal_min_heavy']:.2f}"])
    st.extend(table_split(10, "AF3 30모델 전체 — F = P021970 full apo(93001), H = P021970 helix-swap(93002), S = P021970 array-shuffle(93003), P2 = P027270 full apo(93004), P2H = P027270 helix-swap(93005), DO = P021970 domain-only(93007, 잔기 336–507, 172 aa; 배열 지표 —). "
                              "PAE 단위 Å; pLDDT = 잔기별 all-atom pLDDT 평균의 영역 평균. <b>30모델 모두 has_clash = 0.0, 비결합 &lt;2.0 Å 쌍 0, templates/ 0, _ma_template 0행, chain A = 입력 서열(507 / 427 / 172 aa).</b>",
                          make_table(rows, [20, 20, 30, 26, 34, 32, 32, 32, 32, 36, 36, 36, 34, 30, 30, 22, 27],
                                     font_size=5.5, leading=7.1, aligns=[None, None, "r", "r", "r", "r", "r", "r", "r", "r", "r", "r", "r", "r", "r", "r", "r"])))
    st.append(Spacer(1, 4))

    # ================= 부록 B =================
    st.extend(h1("부록 B", "주장별 판정표"))
    t_verdict = [
        ["#", "시험한 주장", "이 패키지의 시험", "결과", "판정"],
        ["B1", "EukProt v3 EP01124에 motif2 helical-repeat 계열이 있다", "독립 motif2 재스캔(37,366 ORF)", "406 단백질 / 408 부위 vs 기대 50.52 (8.08배); 1단계 주기성 119 단백질", "<b>지지</b>"],
        ["B2", "P021970은 20×15-aa 배열 + WYR 도메인 단백질", "서열 구조 재확인", "507 aa; 단위 2–301(20×15); WYR 336; motif2 432; Ribeiro 2020 Contig_6905[12:507]과 100% 동일", "<b>지지</b>"],
        ["B3", "배열이 15-aa 서열 주기성을 가진다", "BLOSUM62 lag-15 위상 스캔 + 200 셔플", "위상 0 +4.21(P021970) · +5.50(P027270) vs 셔플 −0.51 / −0.48", "<b>지지</b>(보조 양의 위상 명기)"],
        ["B4", "AF3가 P021970 배열을 나선 배열로 접는다", "AF3 F, 5모델", "배열 pLDDT 73.78–75.66; 배열–배열 PAE 21.9–22.4 Å; pTM 0.41–0.43", "<b>부분 지지 — 중간 신뢰; 고정 솔레노이드 미성립</b>"],
        ["B5", "배열 접힘이 helix unit 순서에 의존한다", "AF3 H vs F 및 P2H vs P2", "P021970: 배열 pLDDT 분리 안 됨(75.30–75.81 vs 73.78–75.66); PAE 배열–배열 27.3–27.9 vs 21.9–22.4 Å(5/5, +5.4 Å). P027270: 배열 pLDDT 79.51–80.09 vs 82.63–83.68(5/5, −3.5); <b>PAE 21.30–21.50 vs 12.70 Å(5/5, +8.6–8.8 Å)</b>", "<b>2/2 동족체에서 전역 패킹에 대해 지지</b>"],
        ["B6", "배열 접힘이 잔기 서열(조성 동일 셔플)에 의존한다", "AF3 S vs F", "배열 pLDDT 46.49–47.86 vs 73.78–75.66(5/5 분리, 평균 −27.7); PAE 29.3–30.3 vs 21.9–22.4 Å", "<b>지지(붕괴)</b>"],
        ["B7", "WYR 도메인이 독립적으로 접힌다", "도메인 pLDDT·도메인–도메인 PAE(모든 팔, domain-only 포함)", "도메인 pLDDT 85.88–87.31(F), 87.00–87.51(H), 79.92–81.44(S), 81.71–82.18(P2), 82.61–83.28(P2H), 81.19–82.08(DO); dom–dom PAE 전장 3.0–4.0 Å, 단독 7.50–8.40 Å", "<b>지지</b>"],
        ["B8", "도메인이 배열 위에 도킹한다", "배열–도메인 PAE·접촉", "PAE arr–dom 29.4–31.5 Å; Cα 접촉 &lt;8 Å 0–3(F) 또는 0; 최소 Cα 7.3–11.7 Å(F)", "<b>지지되지 않음</b>"],
        ["B9", "독립 동족체가 배열+도메인 구조를 재현한다", "AF3 P2·P2H (P027270 full apo·helix-swap)", "P2: 배열 pLDDT 82.63–83.68; PAE 배열–배열 12.70 Å(5/5); 도메인 81.71–82.18; arr–dom PAE 29.4–29.5 Å. P2H: 배열 79.51–80.09; PAE 21.30–21.50 Å; 도메인 82.61–83.28", "<b>지지 — 구조와 순서 민감도 재현</b>"],
        ["B10", "단백질이 16–18 nt 상류 표적 RNA/DNA에 결합한다", "—", "표적 서열 비공개; 시험 불가; 지어내지 않음", "<b>시험 안 됨</b>"],
        ["B11", "helix 단위가 3-nt 인식코드에 대응한다", "—", "인식코드·편집부위 비공개", "<b>시험 안 됨</b>"],
        ["B12", "AF3 ranking_score가 가장 잘 접힌 모델을 1순위로 둔다", "30모델 ranking_score 분해", "ranking = pTM + 0.5×fd; 붕괴한 S m0–m2(0.62–0.63; 배열 pLDDT 46.5–47.3)가 F(0.54–0.56), P2(0.57–0.61; pLDDT 82.6–83.7), P2H(0.57–0.62)를 역전; 정말 잘 접힌 DO(0.71–0.74; pTM 0.70–0.73)만 위", "<b>반박 — disorder 함정</b>"],
        ["B13", "has_clash = 0.0은 겹침 없는 좌표를 뜻한다", "비결합 중원자 스캔(30모델)", "30/30 has_clash 0.0; 비결합 &lt;2.0 Å 0쌍; 최소 2.08–2.53 Å", "<b>일치</b>"],
        ["B14", "반복 배열·linker가 WYR 도메인을 간접 안정화한다", "AF3 DO(domain-only) vs F 도메인 블록", "단독: pTM 0.70–0.73, 도메인 pLDDT 81.19–82.08, dom–dom PAE 7.50–8.40 Å; 전장 F: 85.88–87.31, 3.00–3.30 Å(5/5 분리, −5.2 pLDDT); DO ≈ S 도메인(분리 안 됨)", "<b>지지 — ~+5 pLDDT 간접 안정화</b>"],
    ]
    st.extend(table_split(11, "주장별 판정표 — 지지/미지지/미시험을 분리",
                          make_table(t_verdict, [20, 112, 80, 204, 87], font_size=5.9, leading=7.9)))
    st.append(Spacer(1, 6))

    # ================= 부록 C =================
    st.extend(h1("부록 C", "용어"))
    st.append(P(
        "• <b>F / H / S / P2 / P2H / DO</b> — P021970 full apo(seed 93001), P021970 helix-unit swap(93002), P021970 array residue shuffle(93003), "
        "P027270 full apo(93004), P027270 helix-unit swap(93005), P021970 domain-only(93007; 잔기 336–507, 172 aa).<br/>"
        "• <b>pLDDT</b> — 잔기별 신뢰도(0–100); 여기서는 잔기의 모든 원자 평균 → 영역 잔기 평균(중앙값도 병기).<br/>"
        "• <b>PAE</b> — 예측 정렬 오차(Å); 영역 내 모든 쌍의 중앙값(대각 포함), 배열–도메인은 배열 행 × 도메인 열의 중앙값.<br/>"
        "• <b>fraction_disordered</b> — AF3 disorder 기준 이상의 상대 용매 접근도를 가진 단백질 잔기 비율.<br/>"
        "• <b>ranking_score</b> — AF3 단일 체인 ranking = pTM + 0.5 × fraction_disordered − 100 × has_clash(타당성·친화도 점수 아님).<br/>"
        "• <b>완전 분리</b> — 두 조건의 5모델 범위가 겹치지 않음; 교환가능성 가정의 정확 양측 순열확률 2/252 = 0.00794.<br/>"
        "• <b>블록</b> — 1-based 포함 영역: P021970 배열 1–300 / linker 301–334 / 도메인 335–507; P027270 배열 3–198 / linker 199–235 / 도메인 236–427; P021970 domain-only 1–172(= 336–507).<br/>"
        "• <b>서열 정의 단위</b> — P021970 20×15-aa 단위 잔기 2–301; P027270 13×15-aa 단위 잔기 3–197.<br/>"
        "• <b>[미확보]</b> — 공개 자료에서 얻지 못한 값(16–18 nt 표적, 408 부위, 62.7 kb 미토게놈).", "body"))

    st.append(Spacer(1, 8))
    st.append(Rule(CONTENT_W, 0.8, RULE, 2, 4, "left"))
    st.append(P(
        f"<i>{STAMP} · {VERSION} (로컬 빌드; DOI pending (local build)) · Gilboda (@gilboda1), Ph.D. · ORCID 0009-0007-7658-6561 · "
        "AF3 지표는 <code>scripts/01_analyze_af3_30models.py</code>가 <code>results/verified_numbers.json</code>으로 재계산.</i>", "note"))
    return st


def main():
    doc = PaperDoc(OUT_PDF)
    story = build_story()
    doc.build(story)
    print("wrote", OUT_PDF, os.path.getsize(OUT_PDF), "bytes")


if __name__ == "__main__":
    main()
