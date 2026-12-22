# Handoff to Claude Code (22 December 2026)

The work moves from the Claude app session to Claude Code. Everything is committed and pushed to `main` of `kienducnguyen317-netizen/social-A2`. Start each Claude Code session by reading `CLAUDE.md`, then `STATUS.md`, then `draft/A2_notes.md` (v2 section), as `CLAUDE.md` says.

## Setup on a new machine

```bash
git clone https://github.com/kienducnguyen317-netizen/social-A2.git
cd social-A2
pip install pdfplumber python-docx      # case_lines.py, verify_quotes.py, build_apa_docx.py
# optional: LibreOffice (soffice) to render the .docx to PDF for a visual check
```

Skills used by the pipeline (load at the start of a task): `report-instructions` (always), then `cite-audit`, `refine`. If they are not installed in Claude Code, the rules they enforce are summarised in `CLAUDE.md` and `docs/WORKFLOW.md`.

## Where the work stands

| Stage | State |
|---|---|
| Plan | v2 (21 Dec), after the exemplar review (R31); genre model in `docs/A2_report_plan.md` Section 9; all 26 basic questions answered |
| Coding (evidence folder File 1) | Done: 40 cases, random order, saturation at read 23 (Stuart, Case 40), core category "Finding oneself again" |
| Draft | **v2** (`draft/A2_draft_v2.md`), 7,945 counted words (limit 2,000); build `output/A2_draft_v2-formatted.docx` |
| Next stage | **cite-audit of v2**, then refine Phase A (critique loop, stops for the author), then refine Phase B (trim to 2,000, compliance), then the Word build |

## Decisions made in the last session (all in `docs/decisions_log.md`)

1. Saturation point corrected from read 20 to **read 23 (Case 40, Stuart)**: a count of first appearances found later new codes at reads 19 and 23.
2. Exemplar review: plan revised in seven places (core category first in Results; categories in process order; public-data note; memo sentence; Discussion ordered by category with named contrasts; limitations tied to the data type; future study as a test of the core category).
3. **Mixed-methods paragraph is a locked rubric element**, never cut: Morgan (1998) Cell 4, quantitative follow-up (pp. 368, 370); data and methodological triangulation (Noble & Heale, 2019); QPR-15; H0/H1; Morgan's cautions (pp. 365, 371). Six-sentence plan in the plan, Section 5.
4. **Case citations: [Name, page, paragraph, line]**, as in course Example 1; [Case N, page, paragraph, line] where no name is given. Every quote is introduced with its own narrator and context and followed by its link to the core category; no bare lists of cases.
5. Narrators cited by the name in the case file (11 named); the other 29 stay Case N (no names given; Cases 16 and 17 ask not to be named).
6. Narratives described as **written case narratives** (most self-written, some written about the person, e.g. Case 39), not "first-person" or "published by their authors"; psychosis/schizophrenia stated as a commonality found on reading, not a selection criterion (FAQ).

## Open items for the author

1. Canvas URL of the case file (Materials), school name, date and word count on the title page.
2. Exclusion criteria: the case file says some material "should have been described as part of the exclusion criteria". Locked decision is none; decide whether to state an inclusion criterion in Participants.
3. QPR-15 response format and items (Neil et al., 2009, or Law et al., 2014), and a named self-stigma or self-esteem measure with its source: placeholders in Discussion P6.
4. AI use: check Canvas for an AI-use declaration; the single-analyst limitation may need to mention that coding was done with Claude's help (lecturer approved).
5. Due date and number of submission attempts (CLAUDE.md header).
6. Optional: fetch exemplar 3, Green & García-Mieres (2022), fetch list item 10 (structure only).

## What cite-audit must check in v2

- Sources still at "extract" status (read only through research summaries): Busetto et al. (2020, pages), Leamy et al. (2011, Table 2 p. 448 and p. 447), Wood & Alsawy (2018, including the integrate-or-separate finding, volume and pages), Conneely et al. (2021), Hansson et al. (2017), Williams et al. (2015). Retrieve full texts or add them to `docs/fetch_list.md`.
- ABS (2023) figures 42.9% and 21.5% (evidence log E1, E2: REPORTED, not yet VERIFIED).
- Every in-text citation against the reference list, both ways; Slade et al. (2014) pp. 13-15 claims; Morgan and Noble & Heale wording.
- Case references: `python3 output/tools/verify_quotes.py draft/A2_draft_v2.md` (last run: 110 references, 0 problems, all 40 cases quoted). The one-word quote and paraphrases are not machine-checked.

## Tools (all in `output/tools/`, run from the repo root)

| Command | Does |
|---|---|
| `python3 output/tools/show_case.py 7 12` | Print cases paragraph by paragraph with line numbers |
| `python3 output/tools/case_lines.py 14 15` | Print pages as `p14 P2 L3 | text` (layout-based paragraphs) |
| `python3 output/tools/verify_quotes.py draft/<file>.md` | Check every [Name, page, paragraph, line] in the Results against the PDF |
| `python3 output/tools/wordcount.py draft/<file>.md --start "Abstract" --end References` | Word count the brief's way |
| `python3 output/tools/build_apa_docx.py draft/<file>.md output/<file>-formatted.docx --draft` | APA 7 A4 build (title page, page numbers, double spacing, hanging-indent references); `--draft` adds the DRAFT footer and highlights placeholders. Omit `--draft` for the submission build |

## Working rules to keep (full list in CLAUDE.md)

- New draft version only for a big change (cite-audit fixes, applying a critique, the trim); small fixes go into the latest version with one line in `draft/A2_notes.md`.
- Never edit `brief/` or `data/`; never invent a source, page, figure or DOI; never exclude a case for not fitting.
- No literature or statistics in the Results; no case quotes in the Discussion; no sample-size limitation.
- Update `STATUS.md`, `draft/A2_notes.md`, `draft/A2_trimming_guide.md` and `docs/decisions_log.md` at the end of each stage, then commit and push.
