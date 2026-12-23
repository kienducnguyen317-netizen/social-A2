# draft/: versions, audits and refine cycles

Every draft and every refine step is saved here, so each change can be traced, compared with the previous version and undone.

## How the folder works

- **A new version is made only for a big change:** the first draft, a trim, applying a critique, a major restructure of the body or appendices, or a change of similar scale. It is saved as `A2_draft_vN.md`, with a banner line under the title: `**DRAFT vN (what changed). NOT FOR SUBMISSION**`.
- **Small changes go into the latest version:** wording, typos, single-figure or citation fixes. Note each round in one line in the notes and commit it, so git keeps the earlier text. Earlier versions are never edited. (If the repository keeps a separate working copy that the build reads, it always equals the latest version minus the banner.)
- **Every refine step leaves a record** that names the version it read and the version it produced.
- **`A2_notes.md` is the running note between versions.** Its "Current state" block stays true; each new version adds a section.
- **Commit at the end of every stage** with the file names in the message, so `git log draft/` reads as the history.

## File names

| Pattern | What it is | Written by |
|---|---|---|
| `A2_draft_vN.md` | Full report at version N (takes small edits while it is the latest) | first-draft, refine Stage 2, trims, major restructures |
| `A2_trimming_guide.md` | Ranked list of the points that must survive the trim to the word limit | first-draft and every refine step; read by the word-count optimiser |
| `A2_notes.md` | Running note: current state, then a section per version (what changed from the previous version, word count by section, where the locked answers sit, corrections, open items carried forward) | every stage |
| `A2_cite_audit_vN.md` | Cite-audit of draft vN: one verdict per citation, retrieval list, handoff to refine | cite-audit |
| `A2_refine_cN_critique.md` | Refine Phase A, cycle N, Stage 1: critique with item IDs | refine critic |
| `A2_refine_cN_stage2.md` | Stage 2 record for cycle N: each critique item and its outcome (applied, declined, deferred), with the version produced | refine refiner |
| `A2_refine_vN_trim.md` | Phase B trim record: words before and after by section, what was cut or moved to an appendix, the R33 compression check | word-count optimiser |
| `A2_refine_phaseB_stage3_4.md` | Phase B compliance check before the Word build | refine Stage 4 |
| `A2_humanize_vN.md` | Voice pass on vN, only if the author asks for it by name | humanize |

## Version log

| Version | Date | Stage | Counted words | Record |
|---|---|---|---|---|
| v1 | 21 Dec 2026 | first-draft | ~6,650 | `A2_notes.md` v1 section; `output/A2_draft_v1-formatted.docx` |
| v2 | 22 Dec 2026 | Results rewrite (author request) | 7,901 | `A2_notes.md` v2 section; `A2_cite_audit_v2.md`; `A2_refine_c1_critique.md`; `output/A2_draft_v2-formatted.docx` |
| v3 | 22 Dec 2026 | refine cycle 1 (F1 to F36) | 8,312 | `A2_refine_c1_stage2.md`; `A2_refine_c2_critique.md` (S1 on v3) |
| v4 | 22 Dec 2026 | refine cycle 2 (G1 to G13) | 8,741 | `A2_refine_c2_stage2.md`; `A2_refine_c3_critique.md` (S2 on v4) |
| v5 | 22 Dec 2026 | refine cycle 3 (H1 to H11) | 8,990 | `A2_refine_c3_stage2.md`; `A2_refine_c4_critique.md` (S3 on v5) |
| v6 | 22 Dec 2026 | refine cycle 4 (J1 to J11) | 8,936 | `A2_refine_c4_stage2.md`; `A2_refine_c5_critique.md` (S6 on v6) |
| v7 | 22 Dec 2026 | refine cycle 5 (K1 to K11) | 9,073 | `A2_refine_c5_stage2.md`; `A2_refine_c6_critique.md` (S7 on v7) |
| v8 | 22 Dec 2026 | refine cycle 6 (L1 to L5) | 9,074 | `A2_refine_c6_stage2.md`; `A2_refine_c7_critique.md` (S8 on v8) |
| v9 | 22 Dec 2026 | refine cycle 7 (L6 to L15, M1 to M10) | 9,297 | `A2_refine_c7_stage2.md`; `A2_refine_c8_critique.md` (S9 on v9) |
| v10 | 22 Dec 2026 | refine cycle 8 (N1 to N9) | 9,188 | `A2_refine_c8_stage2.md`; `A2_refine_c9_critique.md` (S5, S4, S1 on v10) |
| v11 | 22 Dec 2026 | Phase B trim (P1 to P4 applied to v10 first; v10 now 9,284) | 1,991 | `A2_refine_v11_trim.md`; `A2_refine_v11_critique.md` (S1 to S9 on v11) |
| v12 | 22 Dec 2026 | multi-strategy critique (Q1 to Q13) applied; Case 18 cut | 1,994 | `A2_refine_v12_stage2.md` |
| v13 | 23 Dec 2026 | author's review of v12: case-centred Results, new quote format, no page numbers in citations; case names corrected, Results opening after Kuek et al. | 1,960 | `A2_refine_v13_changes.md`, `A2_cite_audit_v13.md` |
