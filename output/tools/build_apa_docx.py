"""Build an APA 7 student-paper .docx (A4) from a draft Markdown file.

Usage: python3 output/tools/build_apa_docx.py draft/A2_draft_vN.md output/<file>.docx [--draft | --mark]

Markdown conventions read:
- First "# " heading = title (title page, and restated above the Introduction).
- Lines after the title and before "## Abstract" = title-page lines (author, school, course, tutor, date, word count).
- A line starting "**DRAFT" is the draft banner: with --draft it goes on the title page; never in the body.
- "## X" = APA level 1 heading (centred, bold); "### X" = level 2 (flush left, bold).
- "# " heading after the Abstract = restated title (centred, bold) above the Introduction.
- *text* = italics. Placeholders in square brackets that start with an upper-case tag
  ([EVIDENCE NEEDED ...], [TO CONFIRM ...], [OPEN ITEM ...], [Status ...], [Cite-audit ...], [TO FILL ...], [Evidence log ...])
  are highlighted yellow with --draft.
Layout: Times New Roman 12, double spacing, 1-inch margins, page number top right,
first-line indent 0.5 inch (none in the Abstract), References on a new page with a 0.5 inch hanging indent.
Straight quotation marks and apostrophes become curly. --mark highlights placeholders without the draft banner and footer.
With --draft, "DRAFT - NOT FOR SUBMISSION" appears on the title page and in every footer.
"""
import re
import sys
from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK, WD_COLOR_INDEX
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Pt, Inches, Mm

SRC, OUT = sys.argv[1], sys.argv[2]
DRAFT = '--draft' in sys.argv
MARK = DRAFT or '--mark' in sys.argv
PH = re.compile(r'(\[(?:EVIDENCE NEEDED|TO CONFIRM|OPEN ITEM|Status|Cite-audit|TO FILL|Evidence log)[^\]]*\])')
EMPH = re.compile(r'(\*[^*]+\*)')

doc = Document()
sec = doc.sections[0]
sec.page_width, sec.page_height = Mm(210), Mm(297)
for side in ('top_margin', 'bottom_margin', 'left_margin', 'right_margin'):
    setattr(sec, side, Inches(1))
st = doc.styles['Normal']
st.font.name = 'Times New Roman'
st.font.size = Pt(12)
st.element.rPr.rFonts.set(qn('w:eastAsia'), 'Times New Roman')
pf = st.paragraph_format
pf.line_spacing = 2.0
pf.space_before = Pt(0)
pf.space_after = Pt(0)


def page_number(paragraph):
    run = paragraph.add_run()
    for kind, text in (('begin', None), (None, 'PAGE'), ('end', None)):
        if kind:
            el = OxmlElement('w:fldChar')
            el.set(qn('w:fldCharType'), kind)
        else:
            el = OxmlElement('w:instrText')
            el.set(qn('xml:space'), 'preserve')
            el.text = text
        run._r.append(el)


hp = sec.header.paragraphs[0]
hp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
page_number(hp)
if DRAFT:
    fp = sec.footer.paragraphs[0]
    fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = fp.add_run('DRAFT - NOT FOR SUBMISSION')
    r.bold = True


def curly(s):
    s = re.sub(r'(^|[\s(\[*])"', r'\1“', s).replace('"', '”')
    return re.sub(r"(^|[\s(\[“*])'", r'\1‘', s).replace("'", '’')


def add_runs(p, text, bold=False):
    text = curly(text)
    for part in PH.split(text):
        if not part:
            continue
        if PH.fullmatch(part):
            r = p.add_run(part)
            r.bold = bold
            if MARK:
                r.font.highlight_color = WD_COLOR_INDEX.YELLOW
            continue
        for seg in EMPH.split(part):
            if not seg:
                continue
            if EMPH.fullmatch(seg):
                r = p.add_run(seg[1:-1])
                r.italic = True
            else:
                r = p.add_run(seg)
            r.bold = bold


def para(text, align=None, bold=False, indent=True, hanging=False, page_break=False):
    p = doc.add_paragraph()
    if page_break:
        p.paragraph_format.page_break_before = True
    if align:
        p.alignment = align
    if hanging:
        p.paragraph_format.left_indent = Inches(0.5)
        p.paragraph_format.first_line_indent = Inches(-0.5)
    elif indent:
        p.paragraph_format.first_line_indent = Inches(0.5)
    add_runs(p, text, bold)
    return p


lines = open(SRC, encoding='utf-8').read().split('\n')
title = lines[0].lstrip('# ').strip()
i = 1
front, banner = [], None
while not lines[i].startswith('## Abstract'):
    s = lines[i].strip()
    if s.startswith('**DRAFT'):
        banner = s.strip('*')
    elif s:
        front.append(s)
    i += 1

# Title page
for _ in range(3):
    para('', indent=False)
para(title, WD_ALIGN_PARAGRAPH.CENTER, bold=True, indent=False)
para('', indent=False)
for s in front:
    para(s, WD_ALIGN_PARAGRAPH.CENTER, indent=False)
if DRAFT:
    para('', indent=False)
    para('DRAFT - NOT FOR SUBMISSION', WD_ALIGN_PARAGRAPH.CENTER, bold=True, indent=False)
    if banner:
        para(banner, WD_ALIGN_PARAGRAPH.CENTER, indent=False)

section = None
first_after_heading = False
for raw in lines[i:]:
    s = raw.strip()
    if not s or s.startswith('**DRAFT'):
        continue
    if s.startswith('## '):
        section = s[3:].strip()
        para(section, WD_ALIGN_PARAGRAPH.CENTER, bold=True, indent=False,
             page_break=section in ('Abstract', 'References'))
        continue
    if s.startswith('### '):
        para(s[4:].strip(), bold=True, indent=False)
        continue
    if s.startswith('# '):
        section = 'Introduction'
        para(s[2:].strip(), WD_ALIGN_PARAGRAPH.CENTER, bold=True, indent=False, page_break=True)
        continue
    if section == 'Abstract':
        para(s, indent=False)
    elif section == 'References':
        para(s, indent=False, hanging=True)
    else:
        para(s)

doc.save(OUT)
print('saved', OUT)
