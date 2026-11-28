GPT-6 Astra Pro; effort setting not exposed by the runtime.

# Telugu Open Logic Text — revised edition and XeLaTeX build

Completed: 28 November 2026, 09:01 CET (Europe/Berlin).
Run started: 28 November 2026, approximately 04:57 CET (03:57 UTC).

**Final delivery: all 722 units revised and checked; the complete single-file source compiles and the final PDF has passed the recorded visual coverage gate.**

The sentence review compares the complete Telugu units with English commit `2e19d0957dca5effe1e739efb13018573bbc41ce`, reconciles the supplied correction branch and historical findings, and applies the controlled terminology decisions. Review records and build evidence are separate and explicitly linked by SHA-256.

## What is included

- Every complete UTF-8 unit under `te/translation/content/`.
- `te/openlogic-te-Telu-IN-direct-LaTeX-OLP0722.tex`, the XeLaTeX PDF, and the actual final-pass log.
- `te/direct-LaTeX-ASSEMBLY.json`, with the path, byte position, byte length and SHA-256 of all 722 embedded unit bodies.
- All requested TSV ledgers, `OPEN_DECISIONS.md`, `BUILD.md`, and the run account in `records/HOW_THE_RUN_WORKED.md`.
- New build adapters, derived fonts, reproducible review/check scripts, per-unit records, proof notes and bounded computational diagnostics.
- `records/FINAL_MANIFEST.json`, containing the byte length and SHA-256 of every other delivered file.

## Revision and coverage

All **722/722** review records assert the completed sentence comparison and match the current unit bytes. **528** units have changed bytes; **194** already-correct units are retained after review. The latter are explicitly allowed by decision D003: required import drivers, tables and correct prose are not altered gratuitously.

The supplied **226 class-b errata** cover **228 primary unit/erratum pairs**, because ENB-222 spans three files. The separate **ENO-001** is also recorded. Comparator-only associations and before/after dispositions are distinguished in the ledger. All **71** actual English-changed units have explicit inspected dispositions; their identity was checked against the old/current source comparison.

The final four-path run of `check_unit.py` reports **543 OK units** and **179 units with specifically explained checker reports**, with **zero unexplained faults**. Mathematical or structural differences required by a documented correction are not concealed by rewriting the checker. Exact output and the reason for each remaining category are in `CHECKS.tsv` and the per-unit JSON.

`TERMS.tsv` has **1597 sense-qualified English entries**. Its rendering counts describe the supplied input corpus; they are not presented as post-revision frequency counts. The original token census contains **6652** explicit token occurrences. Inflection is distinguished from a competing technical lemma, and related but different concepts remain separate. Derived forms are marked rather than claimed as independently attested.

Historical findings retain their exact source file, identifier and locator. Actions use the requested five-way vocabulary. A still-wrong source finding links to its particular new or supplied erratum row; REV wrappers and occurrence aliases do not create spurious additional defects.

## Record counts

| Table | Data rows |
|---|---:|
| `UNIT_STATUS.tsv` | 722 |
| `CHANGES.tsv` | 2,570 |
| `MEANING_ERRORS.tsv` | 43 |
| `UPSTREAM_CARRIED.tsv` | 79 |
| `RESTORED.tsv` | 10 |
| `ERRATA_APPLIED.tsv` | 230 |
| `KNOWHOW_APPLIED.tsv` | 9,533 |
| `ENGLISH_ERRATA_NEW.tsv` | 818 |
| `CHECKS.tsv` | 722 |
| `CHECK_EVENTS.tsv` | 9,467 |
| `TERMS.tsv` | 1,597 |

These are data-row counts, not counts of distinct mathematical errors. A unit can have several change/disposition rows; a single supplied erratum can have several affected units; statement coverage includes unlabeled prose blocks as well as formal environments.

## Build and visual verification

The final PDF has **861 physical pages**. The recorded build used **three XeLaTeX passes and one BibTeX run**. It has **zero engine/LaTeX errors, undefined references, undefined citations, missing characters, duplicate-label messages, or overfull boxes above 2 pt**. There are **1 total overfull boxes**, the largest **1.64508 pt**. `BUILD.md` gives exact commands, tools, package versions, fonts, nonfatal warning classes and layout decisions.

Actual full-size rendered images of **125 physical pages** were inspected by the named reviewers, including the start page of **all 84 chapters**, front matter, selected dense proof trees, tables, diagrams and the bibliography. After the final language repairs, observations were reused only for byte-identical rerendered PNGs; every changed image was reopened. The recorded bridge binds this evidence to the final PDF SHA-256, with page-specific findings in `records/build/visual-inspections.tsv`. Rendering alone was not counted as inspection.

Every unit document body is embedded byte for byte once in the single-file source. The 720 standalone document wrappers are used only by the complete individual files; the anthology extracts their inner document bodies, and embeds the two unwrapped fragments in full. The manifest records separate raw-file and body hashes, lengths and offsets, all independently verified. The import graph can render a shared unit in both propositional and first-order contexts; the final log records all 722 unique units and their actual uses. Alternative legacy labels are isolated only in the build, with their source text preserved.

The PDF uses the coherent printing profile documented in its reader note and in `BUILD.md`. All conditional alternatives remain in the reviewed unit files and assembly. The branch inventory and runtime evidence describe the rendered profile; they do not claim that every possible profile was separately compiled.

## Meaning of the mathematical check events

The prompt defines sentence-by-sentence translation comparison as a targeted proof check. The event ledger uses that meaning explicitly. It also retains separately authored independent re-proofs, counterexamples, used-and-rechecked arguments and finite computations where performed. A bounded computation is not treated as a universal proof, and neither the whole book nor every proof is claimed to be formally certified.

| Event category | Rows |
|---|---:|
| computation or formal certificate | 7 |
| independent re-proof | 3 |
| refuted, with a refined-statement link | 362 |
| targeted proof check | 8,863 |
| used and rechecked in this run | 232 |

False assertions have explicit links to the refined statements. Typographical defects, missing proof conditions and optional exposition are distinguished from false underlying theorems. Source citations, addresses, hashes and the passages actually read are recorded with the relevant technical or historical evidence; externally retrieved papers are not included.

## Provenance, licence and reproduction

Original work: Open Logic Project, Richard Zach and contributors, *Open Logic Text*, CC BY 4.0, https://openlogicproject.org/. Licence: https://creativecommons.org/licenses/by/4.0/. Input Telugu edition: v1.0.5, 14 November 2026, translated by OpenAI Codex models during September–November 2026. This revision and its mathematical/editorial changes are documented in the supplied ledgers. Attribution is also retained in the edition. Original-language bibliographic titles, source locators and formal rule identifiers remain protected metadata/notation; the exact locator convention is recorded in D027.

English base: `2e19d0957dca5effe1e739efb13018573bbc41ce`, with comparison against `9620cc73f9c8e0ad003c514a5d3748f29611c4c0`. Supplied corrections: `598544252d4ed4dc037d2c68c8e675b428a14d5e`, plus `ENGLISH_ERRATA_OTHER.md`. These commit identities describe the supplied sources.

Reproduction uses the original attached ZIP for the already-supplied Open Logic macros, figures, bibliography and font inputs. They are deliberately not duplicated here. Newly derived fonts and their licence/derivation record are included. Follow `BUILD.md` to unpack the dependencies and run the delivered build script. All 5 checkpoint archives remain separate; their inventory and hashes are recorded in `records/checkpoint_history.json`.

Final PDF SHA-256: `fb5ab4c632749e618d2665aeab4a818ec673f026e3864d9c3d09f7e24a8355c1`.

Single-file LaTeX SHA-256: `f81dee6208d0bc02adc04985598aec987d11e8f1d71d5d946acc1212d3964f3f`.
