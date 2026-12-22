# A2 cite-audit of draft v2 (22 December 2026)

Draft audited: `draft/A2_draft_v2.md`. This file verifies and diagnoses only; the draft has not been changed. Actions go to refine Phase A.

**Result: 43 source citations: 34 VERIFIED, 7 PARTIAL, 2 LOCKED; 0 not found, 0 contradicted, 0 orphans.** Three of the VERIFIED citations need a page fix. **Case material: 110 references, all quoted wording exact and on the cited page; 2 quotes are misread and 6 have context that is wrong or incomplete.**

## How it was checked
- Sources in `sources/`: each cited passage read on its printed page.
- Busetto et al., Conneely et al., Hansson et al.: full text from the PMC open-access dataset (CC BY 4.0), now saved in `sources/`.
- Leamy et al. and Williams et al. (publisher PDFs on cambridge.org), Wood and Alsawy (accepted manuscript, Essex repository), ABS (release page): full text read on 22 December 2026. Not saved in the repository, which is public.
- Reference details: 14 of the 15 entries that have a DOI matched Crossref for title, year, volume, issue and pages (DSM-5-TR matched on title and year). Crossref returned no record for Morgan (1998); its journal, year and page numbers were seen on the OCR copy, but the DOI was not confirmed.
- APA (2022, p. 14) was checked against the verification note, not the book.
- Case quotes: `verify_quotes.py` (110 references, 0 problems), then a separate check of the full wording of every quote, then a reading of the draft sentence against about 900 characters of the PDF text around each quote. **`verify_quotes.py` compares only the first four words of a quote and does not test its context**, so a pass from it alone is not enough after the next edit.

## Priority 1: fix before anything else

| ID | Draft line | Problem | What the text supports | Action |
|---|---|---|---|---|
| A1 | 44, Case 9 "This, I need to change" [16, 2, 10] | **Misread quote.** The draft says she "wanted to change how she told her story". "This" refers to the sentence before it: a "callous covering my soul" that stops her feeling emotion | She wanted to feel her emotions again | Rewrite the context. The code "Wanting change" in File 1 still fits |
| A2 | 84, Vinny "stood up for my right..." [15, 1, 1] | **Misread quote.** Vinny did not thank a friend. He is writing to the author of a book he has read; "my good friend" is another person in the next sentence. The quote also drops "at least to myself" | The recipient of his letter defended his right to call himself non-schizophrenic, "at least to myself" | Correct the person; consider keeping the qualifier |
| A3 | 110, Conneely et al. (2021) | **PARTIAL, and it affects the argument.** Growth as an *understanding* appears in 8 studies, but 43 of 59 also described possible identity gain and positive change, after an initial loss | Four of five understandings frame the change as loss; most studies also describe later gain | Soften the contrast: both the review and the narratives describe loss first and gain later. The Abstract clause "mainly as loss" can stay |
| A4 | 108, Wood and Alsawy (2018) | **PARTIAL.** The draft says people "either integrated psychosis into their identity or separated it". The review describes both inside one stage, reconciliation (manuscript p. 9), not as two alternatives | Reconciliation involved integrating the experience into identity and differentiating the illness from the self | Reword; "matches the two forms" becomes "contains both elements of the two forms" |

## Source citations: PARTIAL and LOCKED

| ID | Draft line | Citation | Verdict | Finding | Action |
|---|---|---|---|---|---|
| A5 | 22 | Busetto et al. (2020), quantitative research | PARTIAL | The paper defines qualitative research (p. 1) and says quantitative studies examine factors already known or suspected (p. 1). It does not define quantitative research as testing hypotheses with predefined variables across large samples | Cut to what p. 1 supports, or cite another methods source for the definition |
| A6 | 36 | Leedy and Ormrod (2005, p. 141), selective coding | PARTIAL | Page 141 says categories are combined into a "story line". The term "core category" does not appear in the extract | Keep the citation on the story line; move "the core category" outside the cited claim |
| A7 | 38 | Braun and Clarke (2021, p. 202) | PARTIAL | The draft claims saturation of "codes and category properties" and denies theoretical saturation. Page 202 defines theoretical saturation partly by category properties, so the two claims conflict. Discussion line 114 says "of codes" only | Delete "and category properties" |
| A8 | 112 | Hansson et al. (2017) | PARTIAL | 106 were randomised but 87 were analysed. The six-month follow-up covered the intervention group only (n = 35), with no control comparison | Add "in the intervention group" to the six-month claim |
| A9 | 112 | Conneely et al. (2021), recommendation | PARTIAL | The review asks clinicians to be aware that change may be positive, negative or neutral and to adapt their approach. It does not recommend discussing it openly | Replace "discuss identity change openly" |
| A10 | 116 (twice) | Noble and Heale (2019) | LOCKED | Reference details confirmed. The text was read on 21 December, but no extract was saved, so both claims could not be re-checked. Search excerpts are consistent with them | Author to supply the two pages (see Retrieval) |

## Page references to correct (claims VERIFIED)

| ID | Draft line | Citation | Correction |
|---|---|---|---|
| A11 | 22 | Azungah (2018, p. 385) | "How" and "why" questions are on p. 387; processes are on p. 385. Cite pp. 385, 387 |
| A12 | 110 | Stuart et al. (2017, pp. 299–300) | 236 participants and the 68% CHIME share are on p. 294; difficulties and identity are on pp. 299–300. Cite pp. 294, 299–300 |
| A13 | 112 | Slade et al. (2014, pp. 14–15) | Peer support is on pp. 14–15; individual placement and support is on p. 16. Cite pp. 14–16 |

## Source citations: VERIFIED

| Draft line | Citation | Note |
|---|---|---|
| 18 | ABS (2023) 42.9%, 21.5%, 4.3 million; disorder types | Seen on the release page. E1 to E3 now VERIFIED; the line 18 marker can go |
| 20 | APA (2022, p. 14) | Via the verification note |
| 20 | AHMAC (2013, p. 79); AHMAC (2013, p. 2) | Both exact in meaning |
| 22 | Azungah (2018, p. 385); Busetto et al. (2020) | Busetto: p. 1. Azungah: see A11 |
| 22 | Busetto et al. (2020), only suspected factors | p. 1; the line 22 marker can go |
| 22 | Azungah (2018, p. 384) | |
| 36 | Leedy and Ormrod (2005, p. 140), twice; (p. 141), three steps and axial coding | |
| 36 | Azungah (2018, p. 391) | Supports inductive reasoning. It is not a source for "no standardised set of questions", which is a statement about this study |
| 38 | Guest et al. (2006, p. 65) | The source says "codebook" |
| 38 | Leedy and Ormrod (2005, p. 140), disconfirming evidence | |
| 106 | Leamy et al. (2011, p. 448): 65 of 87; 57 | Table 2. The 97 papers and 87 studies are on p. 447 |
| 106 | Leamy et al. (2011, p. 447): USA and UK | 70 of 97 papers. The "not primary accounts" limit is on p. 450; add that page |
| 108 | Wood and Alsawy (2018): 17 studies, stages | |
| 108 | Wood and Alsawy: exclusions | Grey literature excluded. Included studies used interviews or focus groups, so "interview studies" is slightly narrow |
| 110 | Stuart et al. (2017), four citations (pp. 299–300, 300, 301, 302) | See A12 for the first |
| 112 | Slade et al. (2014, pp. 14–15); (p. 13) | See A13. The source calls its ten interventions empirically validated (p. 12), so "practices that support" is safe |
| 114 | Ruggiano and Perry (2019, p. 91) | Reported by about half of the studies reviewed |
| 114 | Azungah (2018, p. 394); Braun and Clarke (2021, pp. 210, 202) | Page 210 concerns reflexive thematic analysis; say so if words allow |
| 116 | Morgan (1998, pp. 368, 370, 365, 371) | "Test elements of the theory" is in Figure 1, p. 368; add it beside p. 370 |
| 116 | Williams et al. (2015) | .89 and .74 confirmed; the QPR came from a study led by service user-researchers |

Credibility: every source is peer-reviewed or official, except the assigned textbook. Leamy et al., Guest et al., Morgan and the definition sources are older than ten years and stay as recorded exceptions. No upgrade is required.

## Evidence gaps now closed or narrowed
- **QPR-15 response format: closed.** Five-point Likert scale from 0 (disagree strongly) to 4 (agree strongly); Williams et al. (2015, p. 552). Items in their Table 3 (p. 553) include feeling better about oneself, understanding oneself better and taking charge of one's life, which match the core category directly.
- **Self-stigma or self-esteem measure: narrowed.** Hansson et al. (2017) used the Self-Stigma of Mental Illness Scale-Short Form and the Rosenberg Self-Esteem Scale (internal consistency .87 to .89 in their sample). Hansson et al. can support "as used by"; naming the scale's own source needs that source read.
- **Stronger link available.** Conneely et al. (2021) call for their five understandings to be explored in first-person accounts of psychosis. The current study partly answers that call.

## Case quotes: context to correct
All 40 cases are quoted. The other 101 references showed no conflict between the draft sentence and the text around the quote.

| ID | Draft line | Case | Problem | Action |
|---|---|---|---|---|
| C1 | 84, 98 | Case 13 | "A long illness" is wrong: the narrator calls it a "month-long ordeal" [26, 2]. The care by the husband followed severe side effects of medication, not only illness | Correct both sentences |
| C2 | 94 | Richard [80, 7, 1] | "They" is said to be "his voices"; the passage before it is about delusional thoughts | "referring to his thoughts and voices" |
| C3 | 78 | Case 5 [12, 2, 9] | It was her mantras, not recovery, that brought her "back to self-responsibility" | Reword |
| C4 | 96 | Case 12 [24, 5, 9] | "There is nothing you can't accomplish" depends on finding the right medication and "taking it unfailingly" | Add the condition |
| C5 | 56 | Case 36 [85, 1, 5] | The sentence continues "until towards the end of this time", when a new nurse involved the narrator | Add "for most of that time" |
| C6 | 58 | Case 37 [86, 1, 2] | "For years" is not in the text, which says only that fear kept the narrator away from services | Delete "for years" |
| C7 | several | Cases 5, 6, 11, 12, 14, 32, 35, 36, 37 | The draft uses "he" or "she", but no wording that states the narrator's gender was found | Use "the narrator" or "they", unless the author can point to evidence |

## Reference list
In-text citations and the 18 entries match both ways, with matching years. Neil et al. (2009) and Law et al. (2014) appear only inside a placeholder and need no entry unless used. Nothing in the list is uncited.

## Uncited claims
None that must be sourced. Line 20, "The two can occur separately", is supported by Slade et al. (2014, p. 13); citing it is optional because the brief limits the Introduction to one or two topic references.

## Retrieval requests
1. **Noble and Heale (2019)**, pp. 67–68, https://doi.org/10.1136/ebnurs-2019-103145 (needed for A10, a locked rubric element). RMIT Library, or the free BMJ page.
2. Optional: the source paper for whichever self-stigma or self-esteem scale the author chooses.

## Handoff to refine Phase A
1. Correct A1 to A4 first, then C1 to C7.
2. Soften or trim A5 to A9; correct pages A11 to A13.
3. Remove the "status extract", "cite-audit" and E1/E2 markers, which are now resolved. Keep the markers for the Canvas URL, school name, date and exclusion criteria.
4. Replace the QPR-15 marker with the response format above; the author chooses the self-stigma or self-esteem scale.

## Update, 22 December 2026: A10 closed
The author supplied Noble and Heale (2019). Both citations are **VERIFIED** on p. 67: the purpose of triangulation, and data and methodological triangulation. In v4 the definition now says "data, methods or observers", p. 67 is cited, and the claim that agreement raises confidence is cited to the same page. **Updated totals: 36 verified, 7 partial (all corrected in v3), 0 locked.**
