# A2 Qualitative Lab Report: Processes of Recovery from the Perspective of People Experiencing Mental Illness: project instructions

Author: Vu Anh My (s4198378). Course: BESC1186 Social Psychology (RMIT Vietnam (Hanoi campus)). Individual, 50% (40% lab report + 10% coding evidence folder). Due [TO FILL: due date and time as posted on Canvas]. Coordinator: Merv Jackson; tutor Dr Rahul Sambaraju. Submission: Lab report (.docx, APA 7) and a coding evidence folder (grounded theory analysis + lab report plan; FAQs also list outline/mind map, research log and dated rough draft); [TO FILL: check Canvas] attempt(s).

Keep this file short and stable: rules, locked facts and pointers. **Where the work stands lives in `STATUS.md` and `draft/A2_notes.md`, not here**, because every session loads this file whole and a dated log here grows into thousands of words.

## Read first, every session
1. `STATUS.md`: current stage, current draft version and its word count, what the author must supply next.
2. `draft/A2_notes.md`: the running note between versions (what changed in each version, open items carried forward).
3. `docs/HANDOFF.md`: the move to Claude Code (22 Dec 2026): setup, current stage, open items, tool commands.
4. `SETUP.md`: the cloud environment (which sites work, which fail) and how files reach the repository.

## Sources of truth (in priority order)
1. `brief/`: `A2_FAQs_2026.txt` (newest; wins on conflicts), `A2_rubric_2025.txt` (marking criteria; its topic line "discrimination" and Qualtrics-code row are left over from 2025, see decisions log), `A2_evidence_folder_requirement.txt`. `brief/exemplars/` holds two past HD-style lab reports (genre models only, different topics) and the author's A1 (for the self-review layer of report-planner). Never copy wording or structure-level phrasing from exemplars.
2. `docs/A2_report_plan.md`: the locked plan (basic-question answer sheet, word budget, section plan, source plan, genre model). Do not re-decide a locked answer unless new evidence shows it is wrong; if so, update the plan and say so.
3. `docs/A2_research_return.md`: verified findings, page references and the reference list. Cite only sources listed there. Never invent a source, figure, page or DOI; insert `[EVIDENCE NEEDED: ...]` instead.
4. `sources/`: one plain-text extract per source (keep the PDF beside it as the record). Evaluate a source only from what these files contain.
5. **Case data:** `data/cases/A2_case_material_2026.pdf` (40 written recovery narratives, most self-written, some written about the person; all describe psychosis/schizophrenia; text extract beside it, PDF page numbers = printed page numbers). Every quote or paraphrase is checked against the PDF before it goes in the report.
6. **Numbers:** `docs/A2_evidence_log.md`: every number in the report has a row there (value, primary source and file, date, VERIFIED / REPORTED / DERIVED). A number without a row does not go in the report. Data files stay as downloaded, with a provenance note.
7. `docs/fetch_list.md`: sources that could not be fetched; the author retrieves and uploads them.
8. `docs/decisions_log.md`: every decision the author made, with the date, the options and the reason. Check it before asking a question that may already be answered.

## Skill and pipeline
Load the `report-instructions` skill at the start of every report task and apply it throughout. Pipeline: report-planner → exemplar review (R31) → first-draft → cite-audit → refine Phase A (critique loop) → refine Phase B (trim, compliance check) → build → submit (stages and prompts in `docs/WORKFLOW.md`). report-instructions wins over the workflow skills where they conflict, unless the brief or rubric says otherwise.

## Locked facts (one value everywhere)
- Topic: the process of recovery from the perspective of people experiencing mental illness. Aim stays broad (e.g. "to understand the experiences of recovery from mental illness"); no specific disorder named in the Introduction or aim.
- Method: Grounded Theory (Leedy & Ormrod, 2005) with inductive reasoning; open, axial, selective coding; data saturation (cite a source, e.g. Guest et al., 2006, once verified).
- Case selection: random, by a random number generator over the case numbers; no inclusion or exclusion criteria. Case numbering: by order of appearance in the file (Case 1 = first story); the case-to-page index lives in File 1 of the evidence folder and is fixed before coding starts.
- Cases analysed: all 40, in the random order recorded in File 1. **Saturation point: read 23 (Case 40)**; reads 24 to 40 added no new code (revised 21 December 2026). **Core category (locked 20 December 2026): "Finding oneself again".** Narrators described recovery as finding a self they recognised and valued again: a person with roles, worth and a say in their own life, beyond the patient the illness and other people had made of them. The illness either became one part of that self or was kept outside it, and the self found was sometimes the one they had before and sometimes a stronger one ("a fighter", Case 18). "Again" marks recovery as a return to owning and recognising oneself, not necessarily a return to the person before the illness.
- **Terminology:** the result of the analysis is the **core category** (grounded theory: selective coding integrates the categories around a core category). The brief's word is "theme"; the report states once, in the Method or at the start of the Results, that the core category is the major theme the study reports, then uses "core category" (and "categories" for the axial categories) throughout. Quote the brief's own words unchanged.
- (Add further facts as the plan locks them: citation keys, the proposed quantitative tool. Change a locked fact only on new evidence, and update the plan in the same commit.)

## Constraints
- **Word count:** 2000 (maximum; no minimum) words, hard ceiling 2000. Counted: title-page excluded; abstract, all subheadings (Method, Participants, Materials, Procedure, Results, Discussion), body text and every quote and case citation count. Not counted: title page and the reference list. Suggested split: Abstract 150, Introduction ~250, Method ~200, Results ~650, Discussion ~750. Report the count after every draft or edit, counted that way (`python3 output/tools/wordcount.py draft/<file>.md --start "<first counted heading>" --end References`), and confirm it in the built .docx.
- Referencing: APA 7th edition (rubric and FAQs override the default Harvard and RMIT Harvard in report-instructions); Australian spelling. Case quotes and paraphrases cite **[Name, page, paragraph, line]** in square brackets, as in course Example 1 (author's choice, 22 Dec 2026; FAQs accept "Julie, 2, 9, 5" or "Case 51, 2, 7, 1"): the narrator's name, or "Case N" where no name is given; page; paragraph within the page; line within the paragraph where the quote's first word appears, e.g. [Tess, 14, 4, 3], [Case 3, 7, 2, 4]. Each quote is introduced with its own narrator and context and followed by how it supports the core category; never a bare list of cases without quotes. Check with `python3 output/tools/verify_quotes.py draft/<file>.md`. Case material is NOT in the reference list; the Canvas URL of the class case set goes in Materials.
- Prose only (FAQs: no Q&A format); no tables in the report body.
- **Inductive integrity (rubric deducts marks otherwise):** no literature on recovery or its causes in the Introduction (definitions, statistics, qual vs quant only, one or two references for the topic); no literature search on the theme until the theme is locked; no standardised question set guiding the coding; no discussion, theory or literature in Results; no statistics or percentages in Results; no quotes in Discussion; never exclude a case because it does not fit the theme (broaden the theme instead).
- Results: one major theme (two at most); at least one quote or paraphrase from every case cited; say how each quote supports the theme; show the inductive path (which case first suggested the pattern, when it solidified) and what led to stopping (saturation).
- Discussion: summarise theme; compare with published research (concurrent validity); implications for recovery support and intervention; limitations of qualitative research (**never sample size**); future research: a mixed-methods follow-up, **a rubric element that must always appear and is never cut in trimming**: Morgan's (1998) quantitative follow-up to a principally qualitative study (Cell 4, pp. 368, 370), justified by data and methodological triangulation (Noble & Heale, 2019), with the QPR-15 (Williams et al., 2015) and how it would test the core category; sentence plan in `docs/A2_report_plan.md` Section 5.
- Tense: past tense throughout, future only for future research. First person is allowed by the FAQs, but third person stays the default (author's preference).
- Abstract: about one sentence per rubric point (problem, aim, participants/procedure, result, discussion, implications).

## Build (Word)
- **Page size: A4.** This overrides the page size in the report-instructions `formatting.md` (US Letter); everything else in `formatting.md` applies unless the brief differs.
- APA 7 student paper: title page (bold title, name, school, course code and name, tutor, date, word count; no running head; no participation code, per FAQs), then Abstract (own page), then the title restated in bold above the Introduction (no "Introduction" heading), then Method (Participants, Materials, Procedure), Results, Discussion; References on a new page with a bold centred heading, hanging indent. No table of contents, no heading numbers. Times New Roman 12, double spacing.
- Build with `output/tools/` (see `docs/WORKFLOW.md`, Stage 9). **Once the author edits the .docx by hand, stop rebuilding:** keep their file in `output/` and carry later text changes into it with `patch_docx.py`; rebuilding would erase their edits.

## Cover page
No institution cover sheet was supplied; the APA title page is the cover. Check Canvas for an RMIT assignment cover sheet or AI-use declaration requirement and record it in the decisions log.

## Report voice
Formal academic register (APA 7 psychology lab report), third person, past tense, no contractions, plain formal vocabulary, no filler transitions, no reflexive hedging, no em-dashes or fragments, connected prose paragraphs. State findings directly and flag genuine uncertainty plainly. Name every comparator. Genre: qualitative psychology lab report reporting a study already conducted; the reader is the marker. "The current study" not "this assignment".

## Chat voice
Direct and concise. No preamble.

## Working rules
- **Drafts:** write in Markdown as `draft/A2_draft_vN.md`. **Create a new version only for a big change:** the first draft, a trim, applying a critique, a major restructure of the body or appendices, or a change of similar scale. Small wording changes, typos and single-figure or citation fixes are edited into the latest version, noted in one line in `draft/A2_notes.md` and committed. Earlier versions are never edited. File names for audits, critiques, Stage 2 records and trims are in `draft/README.md`; add each new version to its version log and a section to the notes.
- **Trimming guide:** while drafting and refining, record in `draft/A2_trimming_guide.md` every important analysis, discussion, piece of evidence and point that should survive the trim to the word limit, ranked (1 = most important). Keep it current with each new version. When the word count cannot hold everything, higher-ranked points stay in the body and lower-ranked points are compressed, moved or cut first. Read it before any trim.
- **State:** after every stage or decision, update `STATUS.md` (current state) and record decisions in `docs/decisions_log.md`. Do not add dated state entries to this file.
- Never overwrite files in `brief/` or `data/`; write edited copies alongside or in `output/`.
- **Evidence folder (10% of the grade).** The lecturer has confirmed Claude may help with the coding and the folder (decisions log, 19 December 2026). Claude may read cases, propose open, axial and selective codes, and build the folder files, on two conditions: every code and annotation traces to exact case text with its full reference, checked against the PDF; and the folder records the real order of the work (reading order, when the theme emerged, the saturation point), never a process reconstructed backwards from the final report. The author reviews and owns each coding decision.
- Claude Code is an AI tool used on this assignment: the author checks the course AI policy on Canvas and declares its use if required.
- Cloud session: at the end of every stage, commit with a clear message and push to the session branch. Merge to `main` only when the author asks.
- If the plan or a locked fact changes, update `docs/A2_report_plan.md` and this file in the same commit, and tell the author.
- Before finishing any draft: run the consistency pass (every key number matches its source row or workbook cell and the plan), check every in-text citation against the reference list both ways, and report the word count.
- A source that cannot be fetched goes on `docs/fetch_list.md`; do not replace it with a lower-ranked source unless neither Claude nor the author can obtain it.
