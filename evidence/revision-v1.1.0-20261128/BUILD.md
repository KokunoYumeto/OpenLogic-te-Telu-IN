# XeLaTeX build and page-inspection record

## Final output

The final build completed at **2026-11-28T07:53:17.458488+00:00**. All **722 revised units** had completed review records whose SHA-256 values matched the assembled files. No pending original unit was used. The compiled PDF contains **861 physical A4 pages** and **84 chapters**. Three XeLaTeX passes and one BibTeX run completed successfully.

Stable output names:

- `te/openlogic-te-Telu-IN-direct-LaTeX-OLP0722.tex`
- `te/openlogic-te-Telu-IN-direct-LaTeX-OLP0722.pdf`
- `te/openlogic-te-Telu-IN-direct-LaTeX-OLP0722.log`
- `te/direct-LaTeX-ASSEMBLY.json`

The mechanical build gate and actual page-inspection gate both passed. Their evidence is in `records/build/build-validation.json`, `unit-rendering.json`, `chapter-pages.json`, `visual-qa.json`, and `visual-inspections.tsv`. The substantive bilingual and mathematical review is recorded separately in the unit and statement ledgers.

## Counts from the actual final-pass log

| Check | Count |
|---|---:|
| Engine / LaTeX errors | 0 |
| Undefined reference messages | 0 |
| Undefined citation messages | 0 |
| Missing-character messages | 0 |
| Font warnings | 0 |
| Multiply defined label messages | 0 |
| Changed-label/citation rerun warnings | 0 |
| Overfull boxes | 1 |
| Overfull boxes greater than 2 pt | 0 |
| Largest overfull box, pt | 1.64508 |
| Underfull boxes | 243 |
| Hyperref PDF-string warnings | 167 |
| Prooftrees merged-justification warnings | 5 |
| BibTeX metadata warnings | 6 |
| Unique units entered | 722 |
| Unit uses, including shared PL/FOL contexts | 774 |

The earlier locked-text attempt at 07:30:10 UTC failed on a 25.30727 pt overflow in OLP0310 and a duplicate cleveref companion key in OLP0040. Its actual log and metrics are preserved in `records/build/attempt-20261128T073010/`. The build now supplies an inline break for that set abstract and installs the label remap after cleveref’s begin-document wrapper; no locked unit body was changed. The table above describes only the final successful attempt.

All warning headings and their counts are retained in `build-validation.json`; warnings have not been hidden to manufacture a zero count. The self-extracting source emits one file-overwrite notice per unit and notices for tab-to-space conversion during extraction. Those concern the generated input files; the assembled source retains the original unit bodies byte for byte. The log also records loose boxes, source-package compatibility/deprecation notices, and any float-placement adjustments. PDF-string warnings concern mathematical markup in bookmarks. The printed headings and mathematics remain present.

The prooftrees warnings concern merged justifications on parallel branches in OLP0104 and OLP0463. Their actual rendered pages are included in the final visual inspection. BibTeX metadata warnings concern missing publisher/journal fields or entries containing both author and editor in the supplied bibliography; every citation resolves. The complete original warning text is retained in the log and BibTeX stdout.

## Exact reproduction commands

Keep the supplied attachment ZIP separate from the deliverable; unchanged source dependencies are deliberately not duplicated in this delivery. From a directory containing the attachment ZIP and this `deliverables` directory:

```bash
python -m zipfile -e OLP_TE_REVISION_AND_BUILD_V2_ATTACHMENTS.zip source
python deliverables/te/scripts/build-edition.py --source source --deliverables deliverables --workdir build-work --skip-font-generation
```

The second command is the command used for the final build. It creates an isolated TEXMF work tree, supplies missing packages if needed, generates the XeLaTeX format when absent, verifies the token contracts and review hashes, and assembles the single file. The final build has no `--provisional` or `--allow-pending` option. The supplied `source/te/upstream` dependency tree is read through a work-directory symlink; its macros, figures and bibliography are not copied into the delivery.

Inside `build-work/run`, with the environment established by the runner, the actual typesetting sequence is:

```bash
xelatex -halt-on-error -interaction=nonstopmode -file-line-error openlogic-te-Telu-IN-direct-LaTeX-OLP0722.tex
bibtex openlogic-te-Telu-IN-direct-LaTeX-OLP0722
xelatex -halt-on-error -interaction=nonstopmode -file-line-error openlogic-te-Telu-IN-direct-LaTeX-OLP0722.tex
xelatex -halt-on-error -interaction=nonstopmode -file-line-error openlogic-te-Telu-IN-direct-LaTeX-OLP0722.tex
```

Every subprocess stdout is retained under `records/build/`. To regenerate the four font derivatives from the supplied Telugu fonts and installed Noto Serif Latin fonts, omit `--skip-font-generation`. The font-generation script, input hashes and output hashes are supplied. Package download addresses and archive hashes are recorded in `package-downloads.json` and, when the runner downloads additional archives, `reproduction-package-downloads.json`.

The final render and inspection-coverage commands are:

```bash
python deliverables/te/scripts/prepare-visual-qa.py --deliverables deliverables --output build-work/qa-final-v2 --render --dpi 120 --jobs 4
# Reviewers open the listed full-size page PNGs and write their actual findings.
python deliverables/te/scripts/collect-visual-qa.py --deliverables deliverables
python deliverables/te/scripts/write-build-report.py --deliverables deliverables
```

The collector performs coverage checks only; it does not perform or substitute for visual inspection.

## Engine and supporting tools

| Tool | Exact reported version |
|---|---|
| XeTeX | XeTeX 3.141592653-2.6-0.999996 (TeX Live 2025/dev/Debian) |
| Python | 3.12.14 |
| fontTools | 4.61.1 |
| PyMuPDF | 1.26.6 |
| BibTeX | BibTeX 0.99d (TeX Live 2025/dev/Debian) |
| xdvipdfmx | This is xdvipdfmx Version 20240305 by the DVIPDFMx project team, |
| Poppler pdftoppm | pdftoppm version 26.05.0 |
| Poppler pdfinfo | pdfinfo version 26.05.0 |
| LaTeX2e | LaTeX2e <2024-11-01> patch level 2 |
| LaTeX3 | L3 programming layer <2025-01-18> |

## Fonts and layout

Text uses the newly derived **OLP Telugu Serif** regular, bold, italic and bold-italic files. These merge the supplied Noto Serif Telugu outlines and shaping tables with the corresponding Noto Serif Latin coverage. Telugu outlines remain unchanged; the italic faces use the available regular or bold Telugu outlines alongside italic Latin. All three LaTeX text families select this covered serif family, avoiding broken script transitions at groups and mathematical text boxes. The new family name, retained copyright notices and embedded SIL OFL 1.1 license are documented in `te/fonts/DERIVATION_AND_LICENSE.md`; exact input/output hashes are in `records/build/composite-fonts.json`.

`fontspec` is loaded with `no-math`, preserving the Open Logic mathematical alphabets and accents. The requested CM Bright sans-italic mathematical alphabet uses its actual Type 1 outlines through `hfbright.map`. No math glyph substitution is used to hide a missing character.

The page is A4, with 18 mm left/right and 19/20 mm top/bottom margins. Table padding is 4 pt; contents fields accommodate long Telugu headings and three-digit page numbers. Emergency stretch is 3 em. Signed-formula prefixes expand beyond their 0.8 em minimum when a subscript needs more width. The current-English `maxwidth` wrapper is implemented with `adjustbox`, loaded before the upstream active exclamation-mark token machinery. Overfull-box repairs are build/layout changes; wording is not shortened to make a line fit.

## Assembly, references and complete unit coverage

All 722 complete revised unit files retain their headers, comments and standalone document wrappers. For the single-file book, 720 wrapped units contribute the exact bytes between their document begin/end markers, and 2 unwrapped fragments contribute their whole bytes. Each such body occurs byte for byte exactly once in a `filecontents` block. The manifest separately records the complete revised raw-file SHA-256 and the extracted body SHA-256, byte position and length; these two hashes are not expected to be identical for a wrapped unit. Every body slice is verified against the assembled bytes, while every complete-file hash is checked against its review record. All 55 text tokens use the reviewed `s/S/p/P/a/A` forms from `records/early/reviewed_token_forms.json`; plural and article forms are not inferred by replacing singular strings.

The real Open Logic import graph renders shared PL/FOL units in their respective contexts. Unvisited supplemental units are then included. Repeated imports and duplicate part/chapter headings are skipped only when they have already rendered; nonempty explanatory, editorial and exercise bodies remain available. Exercises print inline rather than depending on deferred import scopes.

Every unit use has balanced begin/end markers in the log and deferred physical/logical page markers in the auxiliary data. Floats have separate markers that travel with the actual table or figure. `unit-pages.tsv` and `unit-rendering.json` preserve this evidence. A boundary page is not a claim that every item on that page belongs to the unit.

There are 12 zero-immediate-flow uses consisting of floating tables; their actual float pages are 707, 708, 715, 748, 750, 772, 775, 833, 834, 835, 836, 842. The only zero-immediate-flow units without floats are OLP-0719, OLP-0646. They are pure import drivers with no explanatory or exercise body; the duplicated chapter heading and their imports have already rendered. There are no unentered or unbalanced units.

OLP0643 has the isolated effective namespace `fol:axd:prv-olp0643:*`, with only noncolliding legacy aliases. The main provability-consistency unit retains its section, contradiction and exhaustive-provability targets. OLP0034 retains the exercise label `sfr:siz:red:prob:nat-nat`, used by the Turing-machine enumeration unit; the fully retained alternate exercise in OLP0040 receives `sfr:siz:red-alt:prob:nat-nat`. These target changes occur in the build adapter, not by dropping either body.

The actual visual review of the 07:38:55 candidate exposed English words generated by cleveref in range, pair and capitalized references. The final build localizes both lowercase and uppercase reference names, uses an en dash for ranges, and Telugu మరియు for pair/list/group conjunctions. The earlier candidate’s log, metrics, page hashes and all four actual inspection reports remain under `records/build/attempt-20261128T073855/`. The minimal terminology corrections found during that review were separately amended and passed the refreshed 722-unit text gate before this final build. `generated-reference-language-check.json` records the final whole-PDF check for the identified numbered-reference patterns. Its sole remaining literal match, OLP0053’s citation postnote `Theorems 132–3` for Dedekind (1888), is retained original bibliographic locator metadata under the protected citation/provenance convention, as recorded in decision D027; it is not a generated cleveref label or an untranslated narrative sentence.

## Conditional reader profile

The complete source retains all conditional branches. This PDF uses one supplied default profile, with PL/FOL context changes and source-local choices. Primitive connective tags are enabled; incompatible defined-connective alternatives are not forced into the same printed calculus. Novice, mathematics, computer-science, philosophy, Turing-machine, lambda-calculus and all four proof-system material are enabled under the supplied defaults and recorded build selections.

Runtime observation records 2623 conditional choices (1969 true and 654 false) and 1548 unit-boundary tag snapshots. Comma-separated tag lists use the upstream OR semantics. Static source guards are in `conditional-inventory.tsv`; actual branches, mutation sites and states are in `conditional-runtime.json`. Helper calls and boundary markers mean runtime counts need not equal literal source-guard counts.

Both modal operators are active in the default reader. OLP0464 retains the original local `prvDiamond` false choice inside a proof; the enclosing group restores it before the subsequent rule/example units. The front-matter reader note states that the unprinted diamond cases are not thereby supplied with a complete proof, and that the modal-tableau chapter’s stated language limits remain applicable. All alternative profiles are available in the source; they have not all been independently compiled.

## Actual final visual inspection

**125 distinct physical pages** have actual full-size image-inspection evidence at 120 dpi with Poppler pdftoppm. They include the start page of every one of the **84 chapters**, front matter, proof trees, rule/truth tables, the selected detailed proof/diagram stress pages, and bibliography. The reconciled records identify final PDF SHA-256 `fb5ab4c632749e618d2665aeab4a818ec673f026e3864d9c3d09f7e24a8355c1`. Rendering alone is not counted as inspection.

Of these pages, **117** retain the exact PNG bytes actually opened during the immediately preceding candidate’s review; their observations are carried only after SHA-256 equality was verified against the final rerender. **8 changed images** received fresh full-size views. The immutable prior reports, per-entry prior PDF/page/time/report hashes, and `visual-image-bridge.json` make this distinction explicit. No changed image inherits an old observation. The final render directory used in this run was `/workspace/scratch/51e4ca3ac88f/build-work/qa-final-v2`.

The exact inspected physical pages are: **1, 2, 3, 19, 24, 31, 39, 46, 51, 52, 62, 73, 81, 89, 94, 108, 121, 134, 142, 150, 157, 169, 181, 189, 194, 212, 231, 238, 239, 240, 241, 251, 262, 276, 288, 295, 304, 309, 317, 337, 357, 371, 388, 396, 410, 425, 428, 429, 430, 443, 449, 453, 459, 468, 481, 484, 485, 486, 488, 500, 505, 510, 511, 512, 513, 516, 524, 535, 544, 557, 566, 573, 574, 575, 577, 578, 583, 584, 585, 588, 594, 598, 607, 614, 618, 624, 630, 635, 636, 637, 638, 639, 640, 642, 647, 654, 663, 664, 665, 669, 677, 683, 688, 695, 706, 725, 745, 758, 769, 784, 797, 806, 814, 818, 819, 820, 823, 824, 837, 841, 842, 843, 855, 856, 861**.

The per-page focus, observed result, inspector, actual inspection time, report path, rendered-image hash and fresh/carryover provenance are in `visual-inspections.tsv`. Chapter numbering, title, source unit and physical/logical page are in `chapter-pages.tsv`. Earlier provisional samples are kept under dated visual-QA filenames and are not counted toward the final gate.

The stress sample includes the repaired OLP0310 set abstraction, expanded OLP0371 triangle proof, OLP0397 RM3 implication array, OLP0104 quantified tableaux, OLP0463 modal tableaux, OLP0459 Euclidean filtration figures, OLP0468 compactness argument, OLP0523–0528 sphere figures, OLP0560 recursion cases, OLP0639 Hilbert diagrams and proof, OLP0684 wide tableau, and OLP0032 pairing-function displays. The per-page records describe actual findings and corrections; the coverage count is not a claim that every one of the PDF’s pages received a separate visual review.

## Final output hashes

| File | SHA-256 |
|---|---|
| Assembled `.tex` | `f81dee6208d0bc02adc04985598aec987d11e8f1d71d5d946acc1212d3964f3f` |
| PDF | `fb5ab4c632749e618d2665aeab4a818ec673f026e3864d9c3d09f7e24a8355c1` |
| Final-pass log | `2e06430d4f70ce465fa0bfbbdabab376e75804010e77c2f5e05c21db2c5ac52c` |

Reviewed token-form table SHA-256: `3b300a18719b6395df87493ed131ba85a2d8b69f842c50cbf2a9fdc93d97015c`.

## Loaded class and package versions

These entries are read from the final log’s actual `listfiles` output. A file that supplies no version metadata is explicitly identified; its dependency provenance remains the supplied archive or the recorded package download.

| Loaded file | Reported version |
|---|---|
| `memoir.cls` | 2025/03/06 v3.8.3 configurable book, report, article document class |
| `xpatch.sty` | 2020/03/25 v0.3a Extending etoolbox patching commands |
| `expl3.sty` | 2025-01-18 L3 programming layer (loader) |
| `l3backend-xetex.def` | 2024-05-08 L3 backend support: XeTeX |
| `xparse.sty` | 2024-08-16 L3 Experimental document command parser |
| `etoolbox.sty` | 2025/02/11 v2.5l e-TeX tools for LaTeX (JAW) |
| `iftex.sty` | 2024/12/12 v1.0g TeX engine tests |
| `mem11.clo` | 2022/07/29 v0.5 memoir class 11pt size option |
| `array.sty` | 2024/10/17 v2.6g Tabular extension package (FMi) |
| `dcolumn.sty` | 2023/07/08 v1.06 decimal alignment package (DPC) |
| `delarray.sty` | 2014/10/28 v1.01 array delimiter package (DPC) |
| `tabularx.sty` | 2023/12/11 v2.12a `tabularx' package (DPC) |
| `booktabs.sty` | 2020/01/12 v1.61803398 Publication quality tables |
| `nameref.sty` | 2023-11-26 v2.56 Cross-referencing by name of section |
| `refcount.sty` | 2019/12/15 v3.6 Data extraction from label references (HO) |
| `ltxcmds.sty` | 2023-12-04 v1.26 LaTeX kernel commands for general use (HO) |
| `infwarerr.sty` | 2019/12/03 v1.5 Providing info/warning/error messages (HO) |
| `gettitlestring.sty` | 2019/12/15 v1.6 Cleanup title references (HO) |
| `kvoptions.sty` | 2022-06-15 v3.15 Key value format for package options (HO) |
| `keyval.sty` | 2022/05/29 v1.15 key=value parser (DPC) |
| `kvsetkeys.sty` | 2022-10-05 v1.19 Key value parser (HO) |
| `verbatim.sty` | 2024-01-22 v1.5x LaTeX2e package for verbatim enhancements |
| `shortvrb.sty` | 2024/10/23 v3.0q Standard LaTeX documentation package V3 (FMi) |
| `textcase.sty` | 2025/02/16 v1.05 Text only upper/lower case changing (DPC) |
| `fontspec.sty` | 2024/05/11 v2.9e Font selection for XeLaTeX and LuaLaTeX |
| `fontspec-xetex.sty` | 2024/05/11 v2.9e Font selection for XeLaTeX and LuaLaTeX |
| `fontenc.sty` | 2021/04/29 v2.0v Standard LaTeX package |
| `adjustbox.sty` | 2025/02/26 v1.3c Adjusting TeX boxes (trim, clip, ...) |
| `xkeyval.sty` | 2022/06/16 v2.9 package option processing (HA) |
| `adjcalc.sty` | 2012/05/16 v1.1 Provides advanced setlength with multiple back-ends (calc, etex, pgfmath) |
| `trimclip.sty` | 2025/02/21 v1.2a Trim and clip general TeX material |
| `graphicx.sty` | 2021/09/16 v1.2d Enhanced LaTeX Graphics (DPC,SPQR) |
| `graphics.sty` | 2024/08/06 v1.4g Standard LaTeX Graphics (DPC,SPQR) |
| `trig.sty` | 2023/12/02 v1.11 sin cos tan (DPC) |
| `xetex.def` | 2022/09/22 v5.0n Graphics/color driver for xetex |
| `collectbox.sty` | 2022/10/17 v0.4c Collect macro arguments as boxes |
| `tc-xetex.def` | 2019/01/04 v2.2 Clipping driver for xetex |
| `ifoddpage.sty` | 2022/10/18 v1.2 Conditionals for odd/even page detection |
| `varwidth.sty` | 2009/03/30 ver 0.92;  Variable-width minipages |
| `upstream/sty/open-logic.sty` | No version string supplied in the loaded file. |
| `babel.sty` | 2025/02/14 v25.4 The multilingual framework for pdfLaTeX, LuaLaTeX and XeLaTeX |
| `english.ldf` | 2017/06/06 v3.3r English support from the babel system |
| `amsmath.sty` | 2024/11/05 v2.17t AMS math features |
| `amstext.sty` | 2021/08/26 v2.01 AMS text |
| `amsgen.sty` | 1999/11/30 v2.0 generic functions |
| `amsbsy.sty` | 1999/11/29 v1.2d Bold Symbols |
| `amsopn.sty` | 2022/04/08 v2.04 operator names |
| `amssymb.sty` | 2013/01/14 v3.01 AMS font symbols |
| `amsfonts.sty` | 2013/01/14 v3.01 Basic AMSFonts support |
| `extarrows.sty` | 2020/03/12 v1.2.0 Some extensible arrows |
| `mathdots.sty` | 2014/06/11 v0.9 Improve and add various macros for dots in math. |
| `isomath.sty` | 2012/09/04 v0.6.1 ISO math style |
| `fixmath.sty` | 2022/10/06 v0.9.1 (WaS) |
| `mfirstuc.sty` | 2022/10/14 v2.08 (NLCT) |
| `subfiles.sty` | 2020/11/14 v2.2 Multi-file projects (package) |
| `import.sty` | 2020/04/01  v 6.2 |
| `framed.sty` | 2011/10/22 v 0.96: framed or shaded text with page breaks |
| `multirow.sty` | 2024/11/12 v2.9 Span multiple rows of a table |
| `longtable.sty` | 2024-10-27 v4.22 Multi-page Table package (DPC) |
| `nicefrac.sty` | 1998/08/04 v0.9b Nice fractions |
| `ifthen.sty` | 2024/03/16 v1.1e Standard LaTeX ifthen package (DPC) |
| `rotating.sty` | 2016/08/11 v2.16d rotated objects in LaTeX |
| `natbib.sty` | 2010/09/13 8.31b (PWD, AO) |
| `tikz.sty` | 2023-01-15 v3.1.10 (3.1.10) |
| `pgf.sty` | 2023-01-15 v3.1.10 (3.1.10) |
| `pgfrcs.sty` | 2023-01-15 v3.1.10 (3.1.10) |
| `pgfcore.sty` | 2023-01-15 v3.1.10 (3.1.10) |
| `pgfsys.sty` | 2023-01-15 v3.1.10 (3.1.10) |
| `xcolor.sty` | 2024/09/29 v3.02 LaTeX color extensions (UK) |
| `pgfcomp-version-0-65.sty` | 2023-01-15 v3.1.10 (3.1.10) |
| `pgfcomp-version-1-18.sty` | 2023-01-15 v3.1.10 (3.1.10) |
| `pgffor.sty` | 2023-01-15 v3.1.10 (3.1.10) |
| `pgfkeys.sty` | No version string supplied in the loaded file. |
| `pgfmath.sty` | No version string supplied in the loaded file. |
| `tikzscale.sty` | 2013/05/22 v0.2.6 tikzscale LaTeX package |
| `letltxmacro.sty` | 2019/12/03 v1.6 Let assignment for LaTeX macros (HO) |
| `xstring.sty` | 2023/08/22 v1.86 String manipulations (CT) |
| `bussproofs.sty` | No version string supplied in the loaded file. |
| `prooftrees.sty` | 2026/02/21 v0.9.3 (SVN Rev: 11666) |
| `svn-prov.sty` | 2010/04/24 v3.1862 Package Date/Version from SVN Keywords |
| `forest.sty` | 2017/07/14 v2.1.5 Drawing (linguistic) trees |
| `pgfopts.sty` | 2014/07/10 v2.1a LaTeX package options with pgfkeys |
| `elocalloc.sty` | 2016/12/15 v0.03 local allocation for LaTeX 2015+ (DPC) |
| `environ.sty` | 2014/05/04 v0.3 A new way to define environments |
| `trimspaces.sty` | 2009/09/17 v1.1 Trim spaces around a token list |
| `inlinedef.sty` | 2008/07/10 v1.0 Inlined expansions within definitions |
| `forest-lib-ext.tagging.sty` | v0.1 |
| `forest-lib-ext.utils.sty` | 2025-12-05 v0.1 |
| `wrapfig.sty` | 2003/01/31  v 3.6 |
| `catchfile.sty` | 2019/12/09 v1.8 Catch the contents of a file (HO) |
| `etexcmds.sty` | 2019/12/15 v1.7 Avoid name clashes with e-TeX commands (HO) |
| `hyperref.sty` | 2024-11-05 v7.01l Hypertext links for LaTeX |
| `kvdefinekeys.sty` | 2019-12-19 v1.6 Define keys (HO) |
| `pdfescape.sty` | 2019/12/09 v1.15 Implements pdfTeX's escape features (HO) |
| `pdftexcmds.sty` | 2020-06-27 v0.33 Utility functions of pdfTeX for LuaTeX (HO) |
| `hycolor.sty` | 2020-01-27 v1.10 Color options for hyperref/bookmark (HO) |
| `stringenc.sty` | 2019/11/29 v1.12 Convert strings between diff. encodings (HO) |
| `pd1enc.def` | 2024-11-05 v7.01l Hyperref: PDFDocEncoding definition (HO) |
| `intcalc.sty` | 2019/12/15 v1.3 Expandable calculations with integers (HO) |
| `puenc.def` | 2024-11-05 v7.01l Hyperref: PDF Unicode definition (HO) |
| `url.sty` | 2013/09/16  ver 3.4  Verb mode for urls, etc. |
| `bitset.sty` | 2019/12/09 v1.3 Handle bit-vector datatype (HO) |
| `bigintcalc.sty` | 2019/12/15 v1.5 Expandable calculations on big integers (HO) |
| `atbegshi-ltx.sty` | 2021/01/10 v1.0c Emulation of the original atbegshi |
| `hxetex.def` | 2024-11-05 v7.01l Hyperref driver for XeTeX |
| `rerunfilecheck.sty` | 2022-07-10 v1.10 Rerun checks for auxiliary files (HO) |
| `atveryend-ltx.sty` | 2020/08/19 v1.0a Emulation of the original atveryend package |
| `uniquecounter.sty` | 2019/12/15 v1.4 Provide unlimited unique counter (HO) |
| `memhfixc.sty` | 2025/03/06 v1.23 hyperref package fixes for memoir class |
| `ntheorem.sty` | 2011/08/15 1.33 |
| `thmtools.sty` | 2023/05/04 v0.76 |
| `thm-patch.sty` | 2023/05/04 v0.76 |
| `parseargs.sty` | 2023/05/04 v0.76 |
| `thm-kv.sty` | 2023/05/04 v0.76 |
| `thm-autoref.sty` | 2023/05/04 v0.76 |
| `aliasctr.sty` | 2023/05/04 v0.76 |
| `thm-listof.sty` | 2023/05/04 v0.76 |
| `thm-restate.sty` | 2023/05/04 v0.76 |
| `thm-ntheorem.sty` | 2023/05/04 v0.76 |
| `cleveref.sty` | 2018/03/27 v0.21.4 Intelligent cross-referencing |
| `upstream/open-logic-locale.sty` | No version string supplied in the loaded file. |
| `upstream/sty/open-logic-referencing.sty` | No version string supplied in the loaded file. |
| `upstream/sty/open-logic-formulas.sty` | No version string supplied in the loaded file. |
| `upstream/sty/open-logic-tokenize.sty` | No version string supplied in the loaded file. |
| `upstream/sty/open-logic-selective.sty` | No version string supplied in the loaded file. |
| `xpunctuate.sty` | 2023/08/13 v2.0 punctuation after command names (PGR) |
| `xspace.sty` | 2014/10/28 v1.13 Space after command names (DPC,MH) |
| `upstream/sty/bussproofs-extra.sty` | No version string supplied in the loaded file. |
| `upstream/sty/ptolemaicastronomy.sty` | No version string supplied in the loaded file. |
| `upstream/open-logic-config.sty` | No version string supplied in the loaded file. |
| `stmaryrd.sty` | 1994/03/03 St Mary's Road symbol package |
| `upstream/open-logic-envs.sty` | No version string supplied in the loaded file. |
| `umsa.fd` | 2013/01/14 v3.01 AMS symbols A |
| `umsb.fd` | 2013/01/14 v3.01 AMS symbols B |
| `Ustmry.fd` | No version string supplied in the loaded file. |
| `untxsyc.fd` | 2012/04/12 Fontinst v1.933 font definitions for U/ntxsyc. |
| `ueuf.fd` | 2013/01/14 v3.01 Euler Fraktur |
| `omlcmbr.fd` | 2005/04/13 v8.1 (WaS) |
| `omlcmbrm.fd` | 2005/04/13 v8.1 (WaS) |

Further build decisions and their reasons are in `records/build/DECISIONS.md`.
