"""YTÜ DD-050 kurallarına göre pandoc referans belgesi (stiller) oluşturur."""
import subprocess
from docx import Document
from docx.enum.style import WD_STYLE_TYPE
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_TAB_ALIGNMENT, WD_TAB_LEADER
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
from docx.shared import Pt, Cm

subprocess.run("pandoc -o ref0.docx --print-default-data-file reference.docx", shell=True, check=True)
d = Document("ref0.docx")
FONT = "Times New Roman"
TEXT_W = Cm(21 - 3.5 - 2.5)


def font(style, size=12, bold=None, italic=None, color_black=True, name=FONT):
    f = style.font
    f.name = name; f.size = Pt(size)
    rpr = style.element.get_or_add_rPr()
    rf = rpr.find(qn("w:rFonts"))
    if rf is None:
        rf = OxmlElement("w:rFonts"); rpr.insert(0, rf)
    for a in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
        rf.set(qn(a), name)
    for a in ("w:asciiTheme", "w:hAnsiTheme", "w:cstheme", "w:eastAsiaTheme"):
        if rf.get(qn(a)) is not None:
            del rf.attrib[qn(a)]
    if bold is not None: f.bold = bold
    if italic is not None: f.italic = italic
    if color_black:
        f.color.rgb = None
        c = rpr.find(qn("w:color"))
        if c is not None: rpr.remove(c)


def para(style, align=None, before=0, after=12, line=1.0, keep_next=False, left=None, first=None, page_break=False):
    pf = style.paragraph_format
    if align is not None: pf.alignment = align
    pf.space_before = Pt(before); pf.space_after = Pt(after)
    pf.line_spacing = line; pf.keep_with_next = keep_next
    if left is not None: pf.left_indent = left
    if first is not None: pf.first_line_indent = first
    pf.page_break_before = page_break


def get(name, base="Normal"):
    for st in d.styles:
        if st.name == name:
            return st
    if True:
        s = d.styles.add_style(name, WD_STYLE_TYPE.PARAGRAPH)
        s.base_style = d.styles[base]
        return s


J, C, L, R = WD_ALIGN_PARAGRAPH.JUSTIFY, WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.RIGHT

# Belge varsayılanı
rpd = d.styles.element.find(qn("w:docDefaults")).find(qn("w:rPrDefault")).find(qn("w:rPr"))
rf = rpd.find(qn("w:rFonts"))
for a in list(rf.attrib): del rf.attrib[a]
for a in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"): rf.set(qn(a), FONT)
lang = rpd.find(qn("w:lang"))
if lang is None:
    lang = OxmlElement("w:lang"); rpd.append(lang)
lang.set(qn("w:val"), "tr-TR")

for n in ["Normal", "Body Text", "First Paragraph"]:
    s = get(n); font(s, 12); para(s, J, 0, 12, 1.0)
s = get("Compact"); font(s, 12); para(s, J, 0, 4, 1.0)

for n, sz, b, a in [("Heading 1", 12, 0, 18), ("Heading 2", 12, 6, 12), ("Heading 3", 12, 6, 12)]:
    s = get(n); font(s, sz, bold=True, italic=False); para(s, L, b, a, 1.0, keep_next=True)

s = get("Title"); font(s, 14, bold=True)

# Kapak
s = get("KapakLogo"); font(s); para(s, C, 36, 36)
s = get("KapakUst"); font(s, 14, bold=True); para(s, C, 0, 0)
s = get("KapakTur"); font(s, 14, bold=True); para(s, C, 54, 30)
s = get("KapakBaslik"); font(s, 18, bold=True); para(s, C, 12, 60, 1.15)
s = get("KapakBilgi"); font(s, 12); para(s, C, 0, 24)
s = get("KapakYer"); font(s, 12); para(s, C, 140, 0)
s = get("Copyright"); font(s, 12); para(s, L, 0, 0)
s = get("CopyrightBosluk"); font(s, 12); para(s, L, 0, 0); s.paragraph_format.line_spacing = Pt(620)

s = get("OnBaslik"); font(s, 12, bold=True); para(s, L, 0, 18, keep_next=True)
s = get("OzetBaslik"); font(s, 12, bold=True); para(s, C, 0, 18)
s = get("ImzaSag"); font(s, 12); para(s, R, 0, 0)

for n, pos in [("ListeSatiri", Cm(3.2)), ("OzgecmisSatiri", Cm(5.0))]:
    s = get(n); font(s, 12); para(s, L, 0, 6, left=pos, first=-pos)
    s.paragraph_format.tab_stops.add_tab_stop(pos)

s = get("SekilOrta"); font(s); para(s, C, 6, 6, keep_next=True)
s = get("SekilBasligi"); font(s, 12, bold=True); para(s, C, 0, 18)
s = get("TabloBasligi"); font(s, 12); para(s, C, 6, 12, keep_next=True)
s = get("Kaynak"); font(s, 12); para(s, L, 0, 6, left=Cm(0.9), first=Cm(-0.9))
s = get("Kod"); font(s, 9.5, name="Courier New"); para(s, L, 0, 0)
s = get("Source Code"); font(s, 9, name="Courier New"); para(s, L, 0, 8)
s = get("TabloMetni"); font(s, 10.5); para(s, L, 0, 0)

for n, ind in [("TOC 1", 0), ("TOC 2", Cm(0.6)), ("TOC 3", Cm(1.2)), ("SekilListesi", 0)]:
    s = get(n); font(s, 12); para(s, L, 0, 6, left=Cm(ind / 360000) if ind else Cm(0))
    s.paragraph_format.tab_stops.add_tab_stop(TEXT_W, WD_TAB_ALIGNMENT.RIGHT, WD_TAB_LEADER.DOTS)
    s.paragraph_format.right_indent = Cm(0)
s = get("SekilListesi"); s.paragraph_format.left_indent = Cm(2.0); s.paragraph_format.first_line_indent = Cm(-2.0)
s.paragraph_format.tab_stops.add_tab_stop(Cm(2.0))
s = get("TOC 1"); s.paragraph_format.left_indent = Cm(0.9); s.paragraph_format.first_line_indent = Cm(-0.9)
s.paragraph_format.tab_stops.add_tab_stop(Cm(0.9))
s = get("TOC 2"); s.paragraph_format.left_indent = Cm(1.8); s.paragraph_format.first_line_indent = Cm(-0.9)
s.paragraph_format.tab_stops.add_tab_stop(Cm(1.8))
s = get("TOC 3"); s.paragraph_format.left_indent = Cm(3.0); s.paragraph_format.first_line_indent = Cm(-1.2)
s.paragraph_format.tab_stops.add_tab_stop(Cm(3.0))
s = get("SayfaEtiketi"); font(s, 12, bold=True); para(s, R, 0, 6)

# Kenar boşlukları
for sec in d.sections:
    sec.page_width, sec.page_height = Cm(21), Cm(29.7)
    sec.left_margin, sec.right_margin = Cm(3.5), Cm(2.5)
    sec.top_margin, sec.bottom_margin = Cm(3), Cm(3)
    sec.footer_distance = Cm(1.5)
d.save("ref.docx")
print("ref.docx ok")
