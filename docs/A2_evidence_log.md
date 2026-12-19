# A2 evidence log

Use this when the assignment has no workbook, or when figures come from outside it (official statistics, market data, reports). **Every number in the report has a row here.** A number without a row does not go in the report.

Status: **VERIFIED** (seen in the primary source on the stated date), **REPORTED** (from research notes or press; check the primary before citing), **DERIVED** (calculated by a script or workbook from VERIFIED inputs; name the script or cell).

Data files: keep the original download untouched (`data/` is read-only once added) and record its source, URL, retrieval date, units and any rows dropped (not filled) in a provenance note or manifest beside it.

| ID | Number or claim | Value | Source (primary, with file path) | Retrieved / as at | Status | Used in |
|---|---|---|---|---|---|---|
| E1 | Lifetime prevalence of any mental disorder, Australians aged 16-85 | 42.9% (8,514,700) | ABS (2023) NSMHW 2020-2022, "Prevalence of mental disorders" section | 19 Dec 2026 (research report) | REPORTED | Introduction |
| E2 | 12-month prevalence of any mental disorder, aged 16-85 | 21.5% (4,263,100) | as E1; not the interim 21.4% | 19 Dec 2026 | REPORTED | Introduction |
| E3 | Population base aged 16-85 | 19,829,600 | as E1 | 19 Dec 2026 | REPORTED | if needed |
