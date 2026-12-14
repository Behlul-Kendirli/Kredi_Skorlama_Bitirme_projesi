"""Markdown -> YTÜ biçimli .docx (iki geçişli: önce sayfa numaraları bulunur, sonra içindekiler doldurulur)."""
import copy, json, re, subprocess, sys
from pathlib import Path

import pandas as pd
from docx import Document
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import qn, nsdecls
from docx.enum.text import WD_ALIGN_PARAGRAPH

HERE = Path(__file__).parent
FIG = HERE.parent / "results" / "figures"
OUT = HERE / "Bitirme_Tezi_Kredi_Skorlama_XAI.docx"
M = "http://schemas.openxmlformats.org/officeDocument/2006/math"
W = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
TEXT_W = 8504  # dxa, 15 cm


# ---------------------------------------------------------------- markdown hazırlığı
def scorecard_md():
    sc = pd.read_csv(HERE.parent / "results" / "skor_karti.csv")
    def fmt(v):
        v = float(v)
        if v == int(v): return f"{int(v)}"
        return f"{v:.3f}".rstrip("0").rstrip(".").replace(".", ",")
    rows, last = [], None
    for _, r in sc.iterrows():
        a, b = r["alt"], r["üst"]
        if a == float("-inf"): rng = f"≤ {fmt(b)}"
        elif b == float("inf"): rng = f"> {fmt(a)}"
        else: rng = f"{fmt(a)} – {fmt(b)}"
        name = r["değişken"] if r["değişken"] != last else ""
        last = r["değişken"]
        rows.append(f"| {name} | {rng} | {r['WoE']:.3f} | {r['puan']:.1f} |".replace(".", ","))
    head = ('::: {custom-style="TabloBasligi"}\nTablo B.1 Skor kartının tamamı (PDO = 20, 600 puan = 50:1 oran)\n:::\n\n'
            "| Değişken | Aralık | WoE | Puan |\n|:--|:--|--:|--:|\n")
    return ("Ek B’de dokuz değişkenli skor kartının bütün aralıkları ve puanları verilmiştir. "
            "Bir başvurunun skoru, her değişkende düştüğü aralığın puanı toplanarak bulunur.\n\n" + head + "\n".join(rows) + "\n")


def prep_md():
    s = (HERE / "tez.md").read_text()
    s = s.replace("[[SCORECARD]]", scorecard_md())
    # tablo başlıklarında "Tablo X.Y" kalın
    s = re.sub(r'(::: \{custom-style="TabloBasligi"\}\n)(Tablo [A-Z0-9]+\.\d+)', r"\1**\2**", s)
    (HERE / "_build.md").write_text(s)


# ---------------------------------------------------------------- yardımcılar
def ptext(p):
    return "".join(t.text or "" for t in p.iter(qn("w:t")))


def style_of(p):
    ps = p.find(qn("w:pPr") + "/" + qn("w:pStyle"))
    return ps.get(qn("w:val")) if ps is not None else None


def set_style(p, sid):
    ppr = p.find(qn("w:pPr"))
    if ppr is None:
        ppr = OxmlElement("w:pPr"); p.insert(0, ppr)
    ps = ppr.find(qn("w:pStyle"))
    if ps is None:
        ps = OxmlElement("w:pStyle"); ppr.insert(0, ps)
    ps.set(qn("w:val"), sid)


def pagebreak_p():
    return parse_xml(f'<w:p {nsdecls("w")}><w:r><w:br w:type="page"/></w:r></w:p>')


def run(text, bold=False, tab_before=False):
    r = OxmlElement("w:r")
    if bold:
        rpr = OxmlElement("w:rPr"); b = OxmlElement("w:b"); rpr.append(b); r.append(rpr)
    if tab_before:
        r.append(OxmlElement("w:tab"))
    t = OxmlElement("w:t"); t.text = text; t.set("{http://www.w3.org/XML/1998/namespace}space", "preserve"); r.append(t)
    return r


def split_tabs(body):
    for t in list(body.iter(qn("w:t"))):
        if "⇥" not in (t.text or ""):
            continue
        r = t.getparent()
        parts = t.text.split("⇥")
        t.text = parts[0]
        anchor = r
        for part in parts[1:]:
            nr = copy.deepcopy(r)
            for x in nr.findall(qn("w:t")): nr.remove(x)
            nr.append(OxmlElement("w:tab"))
            if part:
                nt = OxmlElement("w:t"); nt.text = part
                nt.set("{http://www.w3.org/XML/1998/namespace}space", "preserve"); nr.append(nt)
            anchor.addnext(nr); anchor = nr


def equation_tables(body):
    for p in list(body.iter(qn("w:p"))):
        omp = p.find(f"{{{M}}}oMathPara")
        if omp is None:
            continue
        nxt = p.getnext()
        if nxt is None or nxt.tag != qn("w:p"):
            continue
        m = re.fullmatch(r"\s*\((\d+\.\d+)\)\s*", ptext(nxt))
        if not m:
            continue
        jc = omp.find(f"{{{M}}}oMathParaPr/{{{M}}}jc")
        if jc is not None: jc.set(f"{{{M}}}val", "left")
        tbl = parse_xml(
            f'<w:tbl {nsdecls("w")}><w:tblPr><w:tblW w:w="{TEXT_W}" w:type="dxa"/><w:tblLayout w:type="fixed"/>'
            '<w:tblBorders><w:top w:val="nil"/><w:left w:val="nil"/><w:bottom w:val="nil"/><w:right w:val="nil"/>'
            '<w:insideH w:val="nil"/><w:insideV w:val="nil"/></w:tblBorders>'
            '<w:tblCellMar><w:left w:w="0" w:type="dxa"/><w:right w:w="0" w:type="dxa"/></w:tblCellMar></w:tblPr>'
            f'<w:tblGrid><w:gridCol w:w="{TEXT_W - 850}"/><w:gridCol w:w="850"/></w:tblGrid><w:tr>'
            f'<w:tc><w:tcPr><w:tcW w:w="{TEXT_W - 850}" w:type="dxa"/><w:vAlign w:val="center"/></w:tcPr>'
            '<w:p><w:pPr><w:spacing w:before="0" w:after="0"/><w:ind w:left="340"/><w:jc w:val="left"/></w:pPr></w:p></w:tc>'
            '<w:tc><w:tcPr><w:tcW w:w="850" w:type="dxa"/><w:vAlign w:val="center"/></w:tcPr>'
            '<w:p><w:pPr><w:spacing w:before="0" w:after="0"/><w:jc w:val="right"/></w:pPr></w:p></w:tc></w:tr></w:tbl>')
        cells = tbl.findall(f".//{qn('w:tc')}")
        cells[0].find(qn("w:p")).append(omp)
        cells[1].find(qn("w:p")).append(run(f"({m.group(1)})"))
        spacer = parse_xml(f'<w:p {nsdecls("w")}><w:pPr><w:spacing w:before="0" w:after="0" w:line="120" w:lineRule="exact"/></w:pPr></w:p>')
        p.addprevious(tbl)
        tbl.addnext(spacer)
        body_parent = p.getparent(); body_parent.remove(p); body_parent.remove(nxt)


def format_tables(body):
    for tbl in body.iter(qn("w:tbl")):
        tp = tbl.find(qn("w:tblPr"))
        if tp.find(qn("w:tblCellMar")) is not None:
            continue  # denklem tablosu
        for x in [qn("w:tblStyle"), qn("w:tblW"), qn("w:tblLook"), qn("w:jc"), qn("w:tblBorders"), qn("w:tblLayout")]:
            e = tp.find(x)
            if e is not None: tp.remove(e)
        tp.insert(0, parse_xml(f'<w:tblW {nsdecls("w")} w:w="5000" w:type="pct"/>'))
        tp.append(parse_xml(f'<w:jc {nsdecls("w")} w:val="center"/>'))
        tp.append(parse_xml(
            f'<w:tblBorders {nsdecls("w")}><w:top w:val="single" w:sz="6" w:color="000000"/>'
            '<w:left w:val="single" w:sz="4" w:color="000000"/><w:bottom w:val="single" w:sz="6" w:color="000000"/>'
            '<w:right w:val="single" w:sz="4" w:color="000000"/><w:insideH w:val="single" w:sz="4" w:color="000000"/>'
            '<w:insideV w:val="single" w:sz="4" w:color="000000"/></w:tblBorders>'))
        tp.append(parse_xml(f'<w:tblCellMar {nsdecls("w")}><w:top w:w="30" w:type="dxa"/><w:left w:w="80" w:type="dxa"/>'
                            '<w:bottom w:w="30" w:type="dxa"/><w:right w:w="80" w:type="dxa"/></w:tblCellMar>'))
        tbl.addnext(parse_xml(f'<w:p {nsdecls("w")}><w:pPr><w:spacing w:before="0" w:after="0" w:line="200" w:lineRule="exact"/></w:pPr></w:p>'))
        rows = tbl.findall(qn("w:tr"))
        # sütun genişlikleri: en uzun içeriğe göre (kelime kırılmasını azaltmak için)
        ncol = max(len(tr.findall(qn("w:tc"))) for tr in rows)
        mx = [4] * ncol; longest_word = [4] * ncol
        for tr in rows:
            for j, tc in enumerate(tr.findall(qn("w:tc"))):
                txt = ptext(tc)
                mx[j] = max(mx[j], len(txt))
                longest_word[j] = max([longest_word[j]] + [len(w) for w in txt.split()])
        wts = [max(min(m, 34), lw + 2) for m, lw in zip(mx, longest_word)]
        tot = sum(wts); widths = [int(TEXT_W * w / tot) for w in wts]
        grid = tbl.find(qn("w:tblGrid"))
        for g in list(grid): grid.remove(g)
        for w_ in widths:
            gc = OxmlElement("w:gridCol"); gc.set(qn("w:w"), str(w_)); grid.append(gc)
        lay = OxmlElement("w:tblLayout"); lay.set(qn("w:type"), "fixed"); tp.append(lay)
        for tr in rows:
            for j, tc in enumerate(tr.findall(qn("w:tc"))):
                tcw = tc.find(qn("w:tcPr") + "/" + qn("w:tcW"))
                if tcw is None:
                    tcpr = tc.find(qn("w:tcPr"))
                    if tcpr is None:
                        tcpr = OxmlElement("w:tcPr"); tc.insert(0, tcpr)
                    tcw = OxmlElement("w:tcW"); tcpr.insert(0, tcw)
                tcw.set(qn("w:type"), "dxa"); tcw.set(qn("w:w"), str(widths[j]))
        for i, tr in enumerate(rows):
            trpr = tr.find(qn("w:trPr"))
            if trpr is None:
                trpr = OxmlElement("w:trPr"); tr.insert(0, trpr)
            trpr.append(OxmlElement("w:cantSplit"))
            if i == 0:
                trpr.append(OxmlElement("w:tblHeader"))
            for p in tr.iter(qn("w:p")):
                set_style(p, "TabloMetni")
                if i == 0:
                    for r in p.iter(qn("w:r")):
                        rpr = r.find(qn("w:rPr"))
                        if rpr is None:
                            rpr = OxmlElement("w:rPr"); r.insert(0, rpr)
                        rpr.append(OxmlElement("w:b"))
                if i < len(rows) - 1:  # tabloyu bir arada tut
                    ppr = p.find(qn("w:pPr"))
                    ppr.append(OxmlElement("w:keepNext"))


def style_ids(doc):
    return {s.name: s.style_id for s in doc.styles}


def footer_page(section, fmt):
    section.footer.is_linked_to_previous = False
    f = section.footer
    p = f.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    for r in list(p.runs): r._r.getparent().remove(r._r)
    if fmt is None:
        return
    p._p.append(parse_xml(f'<w:r {nsdecls("w")}><w:fldChar w:fldCharType="begin"/></w:r>'))
    p._p.append(parse_xml(f'<w:r {nsdecls("w")}><w:instrText xml:space="preserve"> PAGE </w:instrText></w:r>'))
    p._p.append(parse_xml(f'<w:r {nsdecls("w")}><w:fldChar w:fldCharType="separate"/></w:r>'))
    p._p.append(parse_xml(f'<w:r {nsdecls("w")}><w:t>1</w:t></w:r>'))
    p._p.append(parse_xml(f'<w:r {nsdecls("w")}><w:fldChar w:fldCharType="end"/></w:r>'))


def set_pgnum(sectPr, fmt, start):
    e = sectPr.find(qn("w:pgNumType"))
    if e is not None: sectPr.remove(e)
    e = OxmlElement("w:pgNumType"); e.set(qn("w:fmt"), fmt); e.set(qn("w:start"), str(start))
    # şema sırası: footerReference... pgSz, pgMar, ..., pgNumType, cols
    cols = sectPr.find(qn("w:cols"))
    if cols is not None: cols.addprevious(e)
    else: sectPr.append(e)


ROMAN = [(10, "x"), (9, "ix"), (5, "v"), (4, "iv"), (1, "i")]
def roman(n):
    out = ""
    for v, s in ROMAN:
        while n >= v: out += s; n -= v
    return out


# ---------------------------------------------------------------- liste girişleri
def collect(body, ids):
    heads, figs, tabs = [], [], []
    h = {ids["Heading 1"]: 1, ids["Heading 2"]: 2, ids["Heading 3"]: 3}
    for p in body.iter(qn("w:p")):
        st = style_of(p); t = ptext(p).strip()
        if st in h and t: heads.append((h[st], t))
        elif st == ids.get("SekilBasligi") and t: figs.append(t)
        elif st == ids.get("TabloBasligi") and t: tabs.append(t)
    return heads, figs, tabs


def entry_p(style_id, num, title, page, numbered=True):
    p = OxmlElement("w:p")
    ppr = OxmlElement("w:pPr"); ps = OxmlElement("w:pStyle"); ps.set(qn("w:val"), style_id); ppr.append(ps)
    if not numbered:
        ppr.append(parse_xml(f'<w:ind {nsdecls("w")} w:left="0" w:firstLine="0"/>'))
    p.append(ppr)
    if numbered:
        p.append(run(num)); p.append(run(title, tab_before=True))
    else:
        p.append(run(title))
    p.append(run(str(page), tab_before=True))
    return p


def split_num(t):
    m = re.match(r"^((?:\d+\.)+\d*|EK [A-Z]:)\s*(.*)$", t)
    if m and not t.startswith("EK"):
        return m.group(1), m.group(2)
    return None, t


def fill_lists(body, ids, pages):
    heads, figs, tabs = collect(body, ids)
    for p in list(body.iter(qn("w:p"))):
        t = ptext(p).strip()
        if t == "[[TOC]]":
            lab = parse_xml(f'<w:p {nsdecls("w")}><w:pPr><w:pStyle w:val="{ids["SayfaEtiketi"]}"/></w:pPr>'
                            '<w:r><w:rPr><w:b/></w:rPr><w:t>Sayfa</w:t></w:r></w:p>')
            p.addprevious(lab)
            for lvl, h in heads:
                num, title = split_num(h)
                p.addprevious(entry_p(ids[f"TOC {lvl}"], num or "", title, pages.get(("h", h), "00"), num is not None))
            p.getparent().remove(p)
        elif t in ("[[LOF]]", "[[LOT]]"):
            items, kind = (figs, "f") if t == "[[LOF]]" else (tabs, "t")
            lab = parse_xml(f'<w:p {nsdecls("w")}><w:pPr><w:pStyle w:val="{ids["SayfaEtiketi"]}"/></w:pPr>'
                            '<w:r><w:rPr><w:b/></w:rPr><w:t>Sayfa</w:t></w:r></w:p>')
            p.addprevious(lab)
            for c in items:
                m = re.match(r"^((?:Şekil|Tablo) [A-Z0-9]+\.\d+)\s+(.*)$", c)
                p.addprevious(entry_p(ids["SekilListesi"], m.group(1), m.group(2), pages.get((kind, c), "00")))
            p.getparent().remove(p)
    return heads, figs, tabs


# ---------------------------------------------------------------- şema sırası
ORDERS = {
    "pPr": "pStyle keepNext keepLines pageBreakBefore framePr widowControl numPr suppressLineNumbers pBdr shd tabs "
           "suppressAutoHyphens kinsoku wordWrap overflowPunct topLinePunct autoSpaceDE autoSpaceDN bidi adjustRightInd "
           "snapToGrid spacing ind contextualSpacing mirrorIndents suppressOverlap jc textDirection textAlignment "
           "textboxTightWrap outlineLvl divId cnfStyle rPr sectPr pPrChange",
    "rPr": "rStyle rFonts b bCs i iCs caps smallCaps strike dstrike outline shadow emboss imprint noProof snapToGrid "
           "vanish webHidden color spacing w kern position sz szCs highlight u effect bdr shd fitText vertAlign rtl cs em "
           "lang eastAsianLayout specVanish oMath",
    "tblPr": "tblStyle tblpPr tblOverlap bidiVisual tblStyleRowBandSize tblStyleColBandSize tblW jc tblCellSpacing tblInd "
             "tblBorders shd tblLayout tblCellMar tblLook tblCaption tblDescription",
    "tcPr": "cnfStyle tcW gridSpan hMerge vMerge tcBorders shd noWrap tcMar textDirection tcFitText vAlign hideMark",
}


MORD = {"rPr": "lit nor scr sty brk aln", "dPr": "begChr sepChr endChr grow shp ctrlPr"}
STYLE_ORD = "name aliases basedOn next link autoRedefine hidden uiPriority semiHidden unhideWhenUsed qFormat locked personal personalCompose personalReply rsid pPr rPr tblPr trPr tcPr tblStylePr"


def normalize(root):
    for tag, order in MORD.items():
        rank = {n: i for i, n in enumerate(order.split())}
        for el in root.iter(f"{{{M}}}{tag}"):
            kids = sorted(list(el), key=lambda k: rank.get(k.tag.split("}")[1], 999))
            for k in kids: el.remove(k)
            for k in kids: el.append(k)
    rank = {n: i for i, n in enumerate(STYLE_ORD.split())}
    for el in root.iter(qn("w:style")):
        kids = sorted(list(el), key=lambda k: rank.get(k.tag.split("}")[1], 999))
        for k in kids: el.remove(k)
        for k in kids: el.append(k)
    for el in root.iter(qn("w:rPr")):
        el.text = None
        for k in el: k.tail = None
    for el in root.iter(f"{{{M}}}rPr"):
        if el.find(f"{{{M}}}nor") is not None:
            for x in el.findall(f"{{{M}}}sty"): el.remove(x)

    for tag, order in ORDERS.items():
        rank = {n: i for i, n in enumerate(order.split())}
        for el in root.iter(qn("w:" + tag)):
            kids = list(el)
            seen = set(); keep = []
            for k in kids:
                ln = k.tag.split("}")[1]
                if ln in seen and ln in ("keepNext", "b", "pageBreakBefore", "jc", "tblLayout"):
                    el.remove(k); continue
                seen.add(ln); keep.append(k)
            keep.sort(key=lambda k: rank.get(k.tag.split("}")[1], 999))
            for k in keep: el.remove(k)
            for k in keep: el.append(k)
    for pm in root.iter(qn("w:pgMar")):
        for a, v in (("header", "709"), ("footer", "850"), ("gutter", "0")):
            if pm.get(qn("w:" + a)) is None: pm.set(qn("w:" + a), v)


# ---------------------------------------------------------------- belge oluşturma
def build(pages):
    subprocess.run(["pandoc", str(HERE / "_build.md"), "-f", "markdown", "-o", str(HERE / "_raw.docx"),
                    "--reference-doc", str(HERE / "ref.docx"), "--no-highlight", "--resource-path", f"{HERE}:{FIG}"], check=True)
    doc = Document(HERE / "_raw.docx")
    ids = style_ids(doc)
    body = doc.element.body
    final_sect = body.find(qn("w:sectPr"))

    # işaretçiler
    seen_roman = False
    for p in list(body.iter(qn("w:p"))):
        t = ptext(p).strip()
        if t == "[[PAGEBREAK]]":
            p.addprevious(pagebreak_p()); p.getparent().remove(p)
        elif t.startswith("[[SECTION:"):
            np_ = parse_xml(f'<w:p {nsdecls("w")}><w:pPr></w:pPr></w:p>')
            sp = copy.deepcopy(final_sect)
            for x in sp.findall(qn("w:footerReference")) + sp.findall(qn("w:headerReference")): sp.remove(x)
            np_.find(qn("w:pPr")).append(sp)
            p.addprevious(np_); p.getparent().remove(p)

    split_tabs(body)
    equation_tables(body)
    format_tables(body)

    # kod blokları
    for p in body.iter(qn("w:p")):
        if style_of(p) == ids.get("Source Code"):
            for r in p.iter(qn("w:r")):
                rpr = r.find(qn("w:rPr"))
                if rpr is not None:
                    for x in rpr.findall(qn("w:rStyle")): rpr.remove(x)

    # ana bölümler yeni sayfadan (ilk bölüm hariç; bölüm sonu zaten yeni sayfa)
    h1 = ids["Heading 1"]; after_roman = False; first = True
    for el in body:
        if el.tag == qn("w:p") and el.find(qn("w:pPr") + "/" + qn("w:sectPr")) is not None:
            after_roman = True; first = True   # son bölüm sonu roman bölümüdür
            continue
        if after_roman and el.tag == qn("w:p") and style_of(el) == h1:
            if first: first = False; continue
            el.find(qn("w:pPr")).append(OxmlElement("w:pageBreakBefore"))

    heads, figs, tabs = fill_lists(body, ids, pages)

    # bölümler ve sayfa numaraları
    secs = doc.sections
    assert len(secs) == 3, len(secs)
    footer_page(secs[0], None)
    footer_page(secs[1], "roman"); set_pgnum(secs[1]._sectPr, "lowerRoman", 2)
    footer_page(secs[2], "decimal"); set_pgnum(secs[2]._sectPr, "decimal", 1)
    for s in secs:
        s.footer_distance = secs[2].footer_distance
    normalize(body); normalize(doc.styles.element)
    doc.save(OUT)
    subprocess.run(f"cd {HERE} && zip -d {OUT.name} '*/' >/dev/null 2>&1 || true", shell=True)
    return heads, figs, tabs


# ---------------------------------------------------------------- sayfa bulma
def render_pdf():
    subprocess.run(["soffice", "--headless", "--convert-to", "pdf", "--outdir", str(HERE), str(OUT)],
                   check=True, capture_output=True)
    pdf = OUT.with_suffix(".pdf")
    n = int(re.search(r"Pages:\s+(\d+)", subprocess.run(["pdfinfo", pdf], capture_output=True, text=True).stdout).group(1))
    texts = [subprocess.run(["pdftotext", "-f", str(i), "-l", str(i), str(pdf), "-"], capture_output=True, text=True).stdout
             for i in range(1, n + 1)]
    return texts


def norm(s):
    return re.sub(r"\s+", " ", s).strip()


def locate(texts, heads, figs, tabs):
    n = len(texts)
    # ana metnin başladığı sayfa: satırı tam "1. GİRİŞ" olan ilk sayfa
    start = next(i for i, t in enumerate(texts) if any(norm(l) == "1. GİRİŞ" for l in t.splitlines()))
    label = {}
    for i in range(n):
        if i < 2: label[i] = None
        elif i < start: label[i] = roman(i)  # pdf 3. sayfa -> ii
        else: label[i] = i - start + 1
    pages = {}
    front = range(2, start); main = range(start, n)
    for lvl, h in heads:
        rng = main if re.match(r"^\d|KAYNAK|EKLER|EK |ÖZGEÇMİŞ", h) else front
        for i in rng:
            if any(norm(l) == norm(h) or (len(h) > 40 and norm(l).startswith(norm(h)[:40])) for l in texts[i].splitlines()):
                pages[("h", h)] = label[i]; break
    for kind, items in (("f", figs), ("t", tabs)):
        for c in items:
            key = norm(c)[:45]
            for i in main:
                if key in norm(texts[i]):
                    pages[(kind, c)] = label[i]; break
    missing = [k for k in [("h", h) for _, h in heads] + [("f", c) for c in figs] + [("t", c) for c in tabs] if k not in pages]
    return pages, missing, start, n


if __name__ == "__main__":
    prep_md()
    pages = {}
    for it in range(3):
        heads, figs, tabs = build(pages)
        texts = render_pdf()
        new, missing, start, n = locate(texts, heads, figs, tabs)
        print(f"geçiş {it}: {n} sayfa, ana metin pdf s.{start + 1}'de başlıyor, bulunamayan: {missing}")
        if new == pages:
            break
        pages = new
    json.dump({f"{k[0]}|{k[1]}": v for k, v in pages.items()}, open(HERE / "_pages.json", "w"), ensure_ascii=False, indent=0)


def fix_package():
    """settings.xml içindeki zoom öğesini şema sırasına taşır ve numaralandırma kimliklerini onarır."""
    import zipfile, shutil, re as _re
    tmp = OUT.with_suffix(".tmp")
    with zipfile.ZipFile(OUT) as zi, zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as zo:
        for it in zi.infolist():
            data = zi.read(it.filename)
            if it.filename == "word/settings.xml":
                x = data.decode()
                m = _re.search(r"<w:zoom [^>]*/>", x)
                if m:
                    x = x.replace(m.group(0), "")
                    x = _re.sub(r"(<w:settings [^>]*>)", r"\1" + m.group(0).replace("\\", "\\\\"), x, count=1)
                data = x.encode()
            zo.writestr(it, data)
    shutil.move(tmp, OUT)


if __name__ == "__main__":
    fix_package()
