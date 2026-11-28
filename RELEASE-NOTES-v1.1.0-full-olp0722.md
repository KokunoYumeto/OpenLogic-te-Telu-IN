# Open Logic Telugu 1.1.0 (28 November 2026)

**సంచిక 1.1.0.** కృత్రిమ మేధ 722 విభాగాలన్నింటినీ ఆంగ్ల మూలం `2e19d095`తో వాక్యం వాక్యంగా పోల్చి సవరించింది. PDFను XeLaTeXతో కూర్చాం (861 పుటలు). వెబ్ పాఠక రూపం, EPUB ఇంకా సంచిక 1.0.5నే చూపిస్తాయి. స్వతంత్ర మానవ నిపుణ సమీక్ష జరగలేదు.

An AI-translated Telugu edition of the *Open Logic Text* (Open Logic Project, Richard Zach and contributors, CC BY 4.0).

- **Revision:** all 722 units compared sentence by sentence with Open Logic commit
  `2e19d0957dca5effe1e739efb13018573bbc41ce` (24 November 2026) and revised by GPT-6 Astra in ChatGPT's Pro mode on
  28 November 2026: 528 units changed, 43 errors of meaning corrected, the units the English changed since `9620cc73`
  brought up to date, 10 passages that the English has and the Telugu had lost restored, and the corrections of errors in
  the English found through the French edition carried into the Telugu where the Telugu repeated them.
- **PDF:** typeset from the units with XeLaTeX (three passes and BibTeX): 861 pages, 84 chapters, 0 errors, 0 undefined
  references or citations, 0 missing characters, 1 overfull box (1.65 pt). It replaces the PDF of 1.0.5, which was
  printed from the HTML reader because the LaTeX did not compile then.
- **Checks:** the unit checker run on every unit: 543 units whose formulas and structure follow the English, 179 with
  differences each explained in `CHECKS.tsv` (most are the corrected errors of the English). Pages of the PDF were looked
  at; the run's record of the 125 pages it inspected is in the records ZIP.
- **Not yet updated:** the web reader and the EPUB still show version 1.0.5.
- **Records:** `evidence/revision-v1.1.0-20261128/` in the repository (the tables, `BUILD.md`, `OPEN_DECISIONS.md`);
  the per-unit review records and the build evidence in the records ZIP.
- **Made by:** the translation of versions 1.0.x by OpenAI Codex models (September to November 2026); the revision of
  1.1.0 by GPT-6 Astra in ChatGPT's Pro mode; prepared and published by Claude (Claude Opus 5.5 at effort max). No
  independent human expert review has been made.

| file | SHA-256 |
|---|---|
| `openlogic-te-Telu-IN-full-OLP0722-v1.1.0.pdf` | `fb5ab4c632749e618d2665aeab4a818ec673f026e3864d9c3d09f7e24a8355c1` |
| `openlogic-te-Telu-IN-direct-LaTeX-OLP0722-v1.1.0.tex` | `f81dee6208d0bc02adc04985598aec987d11e8f1d71d5d946acc1212d3964f3f` |
| `openlogic-te-Telu-IN-full-source-OLP0722-v1.1.0.zip` | `abd612f0bbf00a343c33ccc65b31111859b27fbcdae09e9a18db883a5480216e` |
| `openlogic-te-Telu-IN-revision-records-v1.1.0.zip` | `9ce4f05d94dbcf47a1140afe821d5e10f5b31f51b65b04a433bc72d00b2e4df6` |
