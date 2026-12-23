"""Build an evidence-folder file (.docx, A4) from Markdown with pandoc.
Usage: python3 output/tools/build_folder_docx.py <file.md> <out.docx> [mindmap.png]
The mermaid block is replaced by the picture; bold words in open-coding passages are highlighted yellow."""
import re, subprocess, sys, tempfile, os
from docx import Document
from docx.enum.text import WD_COLOR_INDEX
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Pt, Mm, RGBColor
src, out = sys.argv[1:3]
t = open(src, encoding='utf-8').read()
if len(sys.argv) > 3:
    t = re.sub(r'```mermaid.*?```', lambda m: '![](%s){width=13cm}' % sys.argv[3], t, flags=re.S)
with tempfile.TemporaryDirectory() as d:
    f = os.path.join(d, 'x.md'); open(f, 'w', encoding='utf-8').write(t)
    subprocess.run(['pandoc', f, '-f', 'markdown+lists_without_preceding_blankline-implicit_figures-tex_math_dollars', '-o', out, '--resource-path=' + (os.path.dirname(src) or '.')], check=True)
doc = Document(out)
for s in doc.sections:
    s.page_width, s.page_height = Mm(210), Mm(297)
    s.left_margin = s.right_margin = s.top_margin = s.bottom_margin = Mm(20)
for st in doc.styles:
    if st.type == 1:
        st.font.name = 'Times New Roman'
        rf = st.element.get_or_add_rPr().get_or_add_rFonts()
        for a in ('w:asciiTheme', 'w:hAnsiTheme', 'w:eastAsiaTheme', 'w:cstheme'):
            rf.attrib.pop(qn(a), None)
        if st.name.startswith(('Heading', 'Title')):
            st.font.color.rgb = RGBColor(0, 0, 0); st.font.bold = True; st.font.italic = False
            st.paragraph_format.keep_with_next = True
            st.font.size = Pt({'1': 16, '2': 14, '3': 12}.get(st.name[-1], 11))
doc.styles['Normal'].font.size = Pt(11)
W = {5: [22, 62, 24, 34, 28], 4: [16, 24, 40, 90], 3: [84, 48, 38], 2: [50, 120]}
for tb in doc.tables:
    head = [c.text for c in tb.rows[0].cells]
    w = W[len(head)]
    if head[0] == 'Case': w = [24, 72, 44, 30]
    if head[0] == 'File number' : w = [26, 40, 30, 74]
    if head[0] == 'Category' and len(head) == 3: w = [34, 68, 68]
    if head[0] == 'Later label': w = [85, 85]
    if head[0] == 'Highlighted text': w = [60, 70, 40]
    if head[0] == 'Section': w = [30, 140]
    pr = tb._tbl.tblPr
    for tag in ('w:tblW', 'w:tblLayout', 'w:tblBorders'):
        for e in pr.findall(qn(tag)): pr.remove(e)
    b = OxmlElement('w:tblBorders')
    for side in ('top', 'left', 'bottom', 'right', 'insideH', 'insideV'):
        e = OxmlElement('w:' + side)
        for k, v in (('val', 'single'), ('sz', '4'), ('space', '0'), ('color', '808080')): e.set(qn('w:' + k), v)
        b.append(e)
    tb.autofit = False
    pr.append(b)
    for g, x in zip(tb._tbl.tblGrid.findall(qn('w:gridCol')), w): g.set(qn('w:w'), str(int(x * 56.7)))
    for i, r in enumerate(tb.rows):
        rp = r._tr.get_or_add_trPr(); rp.append(OxmlElement('w:cantSplit'))
        if i == 0 and rp.find(qn('w:tblHeader')) is None: rp.append(OxmlElement('w:tblHeader'))
        for j, c in enumerate(r.cells):
            c.width = Mm(w[j])
            for p in c.paragraphs:
                for run in p.runs:
                    run.font.size = Pt(9.5)
                    if i == 0: run.bold = True
                    elif (head[0], j) in (('Passage', 0), ('Case', 1)) and run.bold: run.font.highlight_color = WD_COLOR_INDEX.YELLOW
for p in doc.paragraphs:
    if p.style.name == 'Block Text':
        p.paragraph_format.keep_with_next = True
        for run in p.runs:
            if run.bold: run.font.highlight_color = WD_COLOR_INDEX.YELLOW
    if re.match(r'3\. Rough draft', p.text): p.paragraph_format.page_break_before = True
for tb in doc.tables:
    for row in tb.rows[:-1]:
        for c in row.cells:
            for p in c.paragraphs: p.paragraph_format.keep_with_next = len(tb.rows) < 8
for tb in doc.tables:
    e = tb._tbl.getprevious()
    if e is not None and e.tag == qn('w:p') and len(tb.rows) < 8:
        from docx.text.paragraph import Paragraph
        Paragraph(e, doc).paragraph_format.keep_with_next = True
doc.save(out)
