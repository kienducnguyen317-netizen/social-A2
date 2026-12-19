"""Print case pages with paragraph and line numbers for exact case citations.

Usage: python3 output/tools/case_lines.py <first_page> [<last_page>]
Output lines look like: p7 P2 L3 | text
P = paragraph number on that printed page; L = line number within that paragraph.
Paragraphs are detected from the PDF layout: a vertical gap of 19 pt or more between
lines starts a new paragraph (normal line spacing is about 16 pt, paragraph gaps about
23.5 pt). Text carried over from the previous page counts as paragraph 1 of the new page.
The printed page number at the top is skipped. Spot-check against the PDF before quoting.
"""
import sys
import pdfplumber

PDF = 'data/cases/A2_case_material_2026.pdf'
GAP = 19.0


def page_paragraphs(pdf, page_no):
    lines = pdf.pages[page_no - 1].extract_text_lines()
    lines = [l for l in lines if l['text'].strip() != str(page_no)]
    paras, cur, prev = [], [], None
    for l in lines:
        if prev is not None and l['top'] - prev >= GAP and cur:
            paras.append(cur)
            cur = []
        cur.append(l['text'].strip())
        prev = l['top']
    if cur:
        paras.append(cur)
    return paras


def main():
    first = int(sys.argv[1])
    last = int(sys.argv[2]) if len(sys.argv) > 2 else first
    with pdfplumber.open(PDF) as pdf:
        for p in range(first, last + 1):
            for pi, para in enumerate(page_paragraphs(pdf, p), 1):
                for li, line in enumerate(para, 1):
                    print(f'p{p} P{pi} L{li} | {line}')


if __name__ == '__main__':
    main()
