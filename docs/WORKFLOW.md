# A2 workflow

Due [TO FILL: due date on Canvas]. Word limit 2000 (hard maximum, abstract and headings count, title page and references do not). One session per stage where possible; end every stage with "Commit and push." Each session reads CLAUDE.md, STATUS.md and `draft/A2_notes.md` first.

**Why the order differs from the usual pipeline.** The rubric rewards inductive reasoning and deducts marks for an Introduction built on literature about recovery. So the theme is built from the cases first (Stages 2 to 3), and the literature search for the Discussion only starts once the theme is locked (Stage 5). The Introduction research (Stage 4) is limited to definitions, statistics and qualitative versus quantitative method.

| # | Stage | What to type | Done when |
|---|---|---|---|
| 1 | Plan | `/report-planner` Plan A2 from brief/ (FAQs win over the 2025 rubric where they conflict). Use brief/exemplars/ for the EMULATE layer and my A1 for SELF-REVIEW. Write docs/A2_report_plan.md with the section word budget (150/250/200/650/750) and a source plan for Introduction and Method only; leave Results and Discussion content open until the theme exists. | Every rubric point has a section and a word allowance |
| 2 | Coding (author) | You read cases in your chosen order and code them. Save your notes, highlighted extracts and code lists in evidence-folder/ (photos fine). Then: "Check my open codes in evidence-folder/ against the case PDF: quote accuracy, page/paragraph/line references, and list any case I read that has no code." | Every case read has codes with exact references |
| 3 | Theme lock | "From my open and axial codes, help me test the candidate core theme: which cases support it, which do not, and whether to broaden it. Do not suggest literature." Lock the theme, the cases analysed, the reading order and the saturation point in CLAUDE.md (Locked facts) and the decisions log. | Theme fits every case analysed; saturation point stated |
| 4 | Intro and Method sources | Research only: a definition of mental illness and recovery (one or two sources), Australian (or WHO) prevalence statistics, qualitative vs quantitative method, grounded theory (Leedy & Ormrod, 2005, in sources/), data saturation. Extracts to sources/, findings to docs/A2_research_return.md, blocked items to docs/fetch_list.md. | Every Intro/Method claim has a verified source |
| 5 | Discussion sources | Now search published research on the locked theme (supporting and contradicting), recovery-oriented intervention, limitations of qualitative research (not sample size), and a validated quantitative scale that measures the theme; Morgan (1998) for mixed methods. Same files as Stage 4. | Each Discussion paragraph has its sources |
| 6 | First draft | `/first-draft` Write draft/A2_draft_v1.md from the plan, the locked theme, my coding and the research return. Start draft/A2_notes.md, the version log and the ranked trimming guide. Report the word count with `python3 output/tools/wordcount.py draft/A2_draft_v1.md --start Abstract --end References`. | Every rubric point covered; every quote checked against the PDF |
| 7 | Cite audit | `/cite-audit` Audit the latest draft against sources/ and the research return, and every case quote against data/cases/; save draft/A2_cite_audit_vN.md. (Verifies only; actions go to refine.) | Every citation and quote has a verdict |
| 8 | Refine Phase A | `/refine` Phase A on the latest draft: critique it against the rubric and the inductive-integrity rules in CLAUDE.md, save draft/A2_refine_cN_critique.md and stop. After I answer, apply fixes as the next version, update the trimming guide, critique again. No trimming. | No rubric, logic or evidence issue left (or I end the loop) |
| 9 | Refine Phase B | `/refine` Phase B: trim to 2000 or below following the trimming guide (record in draft/A2_refine_vN_trim.md), then the compliance check, and stop for me. | At or under 2000; compliance passed |
| 10 | Lab report plan + draft for the folder | "Build evidence-folder/04_lab_report_plan.md from my plan: for each Introduction, Results and Discussion paragraph, the four bullets the evidence brief asks for." Add the dated rough draft (copy of an early version) if the FAQ list applies. | Folder files match evidence-folder/README.md |
| 11 | Build | Build output/A2_lab_report_vN.docx (A4, APA 7): `python3 output/tools/extract_content.py draft/<final>.md`, then `node output/tools/build_docx.js output/<file>.docx`. Render it and report the word count from the .docx. | Validates and renders |
| 12 | Submit | Run the final check on the exact files to upload and update output/submission_checklist.md. | Checklist complete |

## Between stages
- Read the new draft yourself; note what you want changed before the next session.
- Fetch anything on docs/fetch_list.md and upload it to sources/.
- If you edit the .docx in Word, upload it and ask for changes to be patched in (`patch_docx.py`), not rebuilt.

## Final check (Stage 12)
Page size A4; APA 7 title page (no running head, no participation code); word count from the .docx; citations both ways; every case quote matches the PDF with a full reference; no quotes in Discussion; no statistics or literature in Results; limitations do not mention sample size; references on a new page, Australian spelling; evidence folder complete.
