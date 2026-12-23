# Records of the full reading

Every file of this edition (777 files) was read against Richard Zach's English (the master branch of OpenLogicProject/OpenLogic, e96cf52b), sentence by sentence and formula by formula, by Claude Opus 5.5 (Anthropic) at effort xhigh, from 2026-12-22 16:34 to 2026-12-22 22:31 UTC. The changes are in commit [`dd5159b4`](https://github.com/KokunoYumeto/OpenLogic-te-Telu-IN/commit/dd5159b4e72db5584a27ea3e86fcd5966b809ce5) and later commits that name this reading. A row whose reason names another model was written by that model.

- `full_reading_changes.tsv`: one row for each change: the file, the line, the kind of change, the text before and after, and the reason, which quotes his English at that place. The kinds:
  - `less` (837): words of his that had been dropped, put back;
  - `more` (141): words he does not have, taken out;
  - `meaning` (235): the meaning corrected;
  - `grammar` (52): the grammar corrected;
  - `term` (357): a term of the edition's glossary corrected;
  - `ours` (135): a correction of ours that his master does not have, taken out (it stays in our separate list of proposed corrections).
- `full_reading_ledger.tsv`: one row for each file read: its paragraphs, its changes and the places where his own text has a slip. A later row for the same file counts it again after a later change.

Where his own text has a slip (340 places), the edition keeps his reading. These places are reported to him separately and are not listed here.

## Term pass

After the full reading, each point of the edition's term list (one sense of his English written in more than one way) was decided by Claude Opus 5.5 (Anthropic) at effort xhigh on 23 December 2026: one form for each sense, read at every place against his English, with the source the form is taken from. The changes are in the commit that adds these files.

- `term_pass_decisions.tsv`: one row for each decision (11 rows; a point with several senses has a row for each): the sense of his English, the forms the edition had, the decision, the reason, the source and the places changed.
- `term_pass_changes.tsv`: one row for each change (426 rows, in 102 files): the file, the line, the kind, the text before and after, and the reason, which quotes his English at that place. The kinds:
  - `term` (424): a term set to the form decided for its sense;
  - `less` (2): words of his that had been dropped, put back.
- 4 of the rows (photo credits, guide pages, keywords of the PDFs, and places the pass had not reached) were written by Claude Opus 5.5 at effort max, which gave those places the forms decided in the pass; their reasons say so.
- `TERMS.tsv` (in the top folder) has a column `source`: for each row the work its form is taken from, or `ours` where no source was found.
