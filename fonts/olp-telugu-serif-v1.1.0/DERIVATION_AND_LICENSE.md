# Composite fonts for the Telugu edition

These four font files are new derivatives named **OLP Telugu Serif**. They merge the glyph coverage of Noto Serif (Roman, italic and bold faces) with the supplied Noto Serif Telugu outlines and shaping tables. No Telugu glyph outline was redrawn. The full SIL Open Font License 1.1 is embedded in each font’s name-table licence field; both original copyright notices are retained in the copyright field.

The reason for combining the coverage is technical: automatic XeTeX font transitions can lose state across TeX groups and mathematical text boxes. Using one font per style preserves Telugu shaping while ensuring that Latin letters and punctuation remain available in the same text run. The Roman, sans and monospace LaTeX text families currently select this fully covered serif face; mathematical symbol fonts remain those selected by Open Logic.

Input paths, SHA-256 values, output hashes, and coverage counts are in `records/build/composite-fonts.json`. The font generation command is documented in `BUILD.md`; `make-composite-fonts.py` reproduces the derivative files. Noto Serif inputs in the execution environment are the Google Noto distribution installed under `/usr/share/fonts/truetype/noto`; the Telugu inputs are the user-supplied edition fonts. Both use SIL OFL 1.1.

Copyright 2015 Google LLC; copyright 2019–2022 Google LLC. Derivative assembly and family renaming: Open Logic Telugu revision run, 28 November 2026.
