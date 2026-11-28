# Revision records of edition 1.1.0 (28 November 2026)

The revision run's own records (GPT-6 Astra in ChatGPT's Pro mode; run of 28 November 2026, 03:57-08:01 UTC).
`RUN_README.md` is the run's report, with the counts of every table.

| file | what it is |
|---|---|
| `UNIT_STATUS.tsv` | every unit: status, the unit checker's result, the number of changes |
| `CHANGES.tsv` | every change: unit, old Telugu, new Telugu, the reason |
| `MEANING_ERRORS.tsv` | the errors of meaning corrected |
| `UPSTREAM_CARRIED.tsv` | the English changes between `9620cc73` and `2e19d095`, carried into the Telugu |
| `RESTORED.tsv` | passages that the English has and the Telugu had lost, restored |
| `ERRATA_APPLIED.tsv` | the corrections of errors in the English, carried into the Telugu |
| `ENGLISH_ERRATA_NEW.tsv` | further errors of the English the run found |
| `KNOWHOW_APPLIED.tsv` | how each record of the edition's earlier work was acted on |
| `TERMS.tsv` | the term decisions: English term, the renderings found, the rendering decided, the evidence |
| `CHECKS.tsv` | the unit checker's output for every unit, with the explanation of each difference |
| `CHECK_EVENTS.tsv` | the check events of every statement |
| `OPEN_DECISIONS.md` | the cases the run decided itself |
| `BUILD.md` | the XeLaTeX build: commands, versions, fonts, counts |
| `HOW_THE_RUN_WORKED.md` | how the run went |
| `direct-LaTeX-ASSEMBLY.json`, `openlogic-te-Telu-IN-direct-LaTeX-OLP0722.log` | where each unit stands in the single-file LaTeX; the final build log |
