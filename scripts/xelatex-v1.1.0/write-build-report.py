#!/usr/bin/env python3
"""Write BUILD.md from the final compilation and actual visual QA evidence."""
from pathlib import Path
import argparse, csv, datetime, hashlib, json, platform, subprocess

NAME = 'openlogic-te-Telu-IN-direct-LaTeX-OLP0722'

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--deliverables', type=Path, required=True)
    args = parser.parse_args()
    out = args.deliverables.resolve()
    rec = out / 'records/build'
    read = lambda name: json.loads((rec / name).read_text())
    build = read('build-validation.json')
    visual = read('visual-qa.json')
    units = read('unit-rendering.json')
    conditional = read('conditional-runtime.json')
    chapters = read('chapter-pages.json')
    preflight = read('preflight.json')
    plan = read('visual-plan.json')
    bridge = read('visual-image-bridge.json')
    manifest = json.loads((out / 'te/direct-LaTeX-ASSEMBLY.json').read_text())
    assert build['release_build_gate_passed'], 'Compilation gate is not complete.'
    assert visual['all_required_pages_inspected'], 'Actual visual inspection is incomplete.'
    assert visual['pdf_sha256'] == build['pdf_sha256'] == chapters['pdf_sha256']
    assert bridge['pdf_sha256'] == plan['pdf_sha256'] == build['pdf_sha256']
    for suffix, key in [('tex', 'assembled_sha256'), ('pdf', 'pdf_sha256'), ('log', 'log_sha256')]:
        assert hashlib.sha256((out / 'te' / (NAME + '.' + suffix)).read_bytes()).hexdigest() == build[key]
    import fitz, fontTools
    versions = {'XeTeX': build['engine'], 'Python': platform.python_version(),
                'fontTools': fontTools.__version__, 'PyMuPDF': fitz.VersionBind}
    for key, command in [('BibTeX', ['bibtex', '--version']), ('xdvipdfmx', ['xdvipdfmx', '--version']),
                         ('Poppler pdftoppm', ['pdftoppm', '-v']), ('Poppler pdfinfo', ['pdfinfo', '-v'])]:
        run = subprocess.run(command, text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, check=True)
        versions[key] = run.stdout.splitlines()[0]
    log = (out / 'te' / (NAME + '.log')).read_text(errors='replace')
    for line in log.splitlines():
        if line.startswith('LaTeX2e <'): versions.setdefault('LaTeX2e', line)
        if line.startswith('L3 programming layer <'): versions.setdefault('LaTeX3', line)
    (rec / 'tool-versions.json').write_text(json.dumps(versions, ensure_ascii=False, indent=2) + '\n')
    packages = list(csv.DictReader((rec / 'package-versions.tsv').open(), delimiter='\t'))
    floats = [row for row in units['zero_immediate_page_flow_uses'] if row['float_pages']]
    zero_body = [row for row in units['zero_immediate_page_flow_uses'] if not row['float_pages']]
    assert all(row['unit_id'] in {'OLP-0719', 'OLP-0646'} for row in zero_body), 'Unexplained unit with no rendered content.'
    lines = ['# XeLaTeX build and page-inspection record', '', '## Final output', '',
             f"The final build completed at **{build['date_utc']}**. All **722 revised units** had completed review records whose SHA-256 values matched the assembled files. No pending original unit was used. The compiled PDF contains **{build['physical_pages']} physical A4 pages** and **84 chapters**. Three XeLaTeX passes and one BibTeX run completed successfully.", '',
             'Stable output names:', '',
             *['- `te/' + NAME + '.' + suffix + '`' for suffix in ['tex', 'pdf', 'log']],
             '- `te/direct-LaTeX-ASSEMBLY.json`', '',
             'The mechanical build gate and actual page-inspection gate both passed. Their evidence is in `records/build/build-validation.json`, `unit-rendering.json`, `chapter-pages.json`, `visual-qa.json`, and `visual-inspections.tsv`. The substantive bilingual and mathematical review is recorded separately in the unit and statement ledgers.', '',
             '## Counts from the actual final-pass log', '',
             '| Check | Count |', '|---|---:|']
    for label, key in [('Engine / LaTeX errors', 'errors'), ('Undefined reference messages', 'undefined_references'),
                       ('Undefined citation messages', 'undefined_citations'), ('Missing-character messages', 'missing_characters'),
                       ('Font warnings', 'font_warnings'), ('Multiply defined label messages', 'multiply_defined_labels'),
                       ('Changed-label/citation rerun warnings', 'rerun_reference_warnings'),
                       ('Overfull boxes', 'overfull_boxes'), ('Overfull boxes greater than 2 pt', 'overfull_boxes_over_2pt'),
                       ('Largest overfull box, pt', 'largest_overfull_box_pt'), ('Underfull boxes', 'underfull_boxes'),
                       ('Hyperref PDF-string warnings', 'hyperref_pdf_string_warnings'),
                       ('Prooftrees merged-justification warnings', 'prooftrees_merged_justification_warnings'),
                       ('BibTeX metadata warnings', 'bibtex_metadata_warnings'), ('Unique units entered', 'unique_rendered_units'),
                       ('Unit uses, including shared PL/FOL contexts', 'total_unit_uses')]:
        lines.append(f'| {label} | {build[key]} |')
    lines += ['', 'The earlier locked-text attempt at 07:30:10 UTC failed on a 25.30727 pt overflow in OLP0310 and a duplicate cleveref companion key in OLP0040. Its actual log and metrics are preserved in `records/build/attempt-20261128T073010/`. The build now supplies an inline break for that set abstract and installs the label remap after cleveref’s begin-document wrapper; no locked unit body was changed. The table above describes only the final successful attempt.', '', 'All warning headings and their counts are retained in `build-validation.json`; warnings have not been hidden to manufacture a zero count. The self-extracting source emits one file-overwrite notice per unit and notices for tab-to-space conversion during extraction. Those concern the generated input files; the assembled source retains the original unit bodies byte for byte. The log also records loose boxes, source-package compatibility/deprecation notices, and any float-placement adjustments. PDF-string warnings concern mathematical markup in bookmarks. The printed headings and mathematics remain present.', '',
              'The prooftrees warnings concern merged justifications on parallel branches in OLP0104 and OLP0463. Their actual rendered pages are included in the final visual inspection. BibTeX metadata warnings concern missing publisher/journal fields or entries containing both author and editor in the supplied bibliography; every citation resolves. The complete original warning text is retained in the log and BibTeX stdout.', '',
              '## Exact reproduction commands', '',
              'Keep the supplied attachment ZIP separate from the deliverable; unchanged source dependencies are deliberately not duplicated in this delivery. From a directory containing the attachment ZIP and this `deliverables` directory:', '',
              '```bash', 'python -m zipfile -e OLP_TE_REVISION_AND_BUILD_V2_ATTACHMENTS.zip source',
              'python deliverables/te/scripts/build-edition.py --source source --deliverables deliverables --workdir build-work --skip-font-generation', '```', '',
              'The second command is the command used for the final build. It creates an isolated TEXMF work tree, supplies missing packages if needed, generates the XeLaTeX format when absent, verifies the token contracts and review hashes, and assembles the single file. The final build has no `--provisional` or `--allow-pending` option. The supplied `source/te/upstream` dependency tree is read through a work-directory symlink; its macros, figures and bibliography are not copied into the delivery.', '',
              'Inside `build-work/run`, with the environment established by the runner, the actual typesetting sequence is:', '', '```bash',
              'xelatex -halt-on-error -interaction=nonstopmode -file-line-error ' + NAME + '.tex',
              'bibtex ' + NAME,
              'xelatex -halt-on-error -interaction=nonstopmode -file-line-error ' + NAME + '.tex',
              'xelatex -halt-on-error -interaction=nonstopmode -file-line-error ' + NAME + '.tex', '```', '',
              'Every subprocess stdout is retained under `records/build/`. To regenerate the four font derivatives from the supplied Telugu fonts and installed Noto Serif Latin fonts, omit `--skip-font-generation`. The font-generation script, input hashes and output hashes are supplied. Package download addresses and archive hashes are recorded in `package-downloads.json` and, when the runner downloads additional archives, `reproduction-package-downloads.json`.', '',
              'The final render and inspection-coverage commands are:', '', '```bash',
              'python deliverables/te/scripts/prepare-visual-qa.py --deliverables deliverables --output build-work/qa-final-v2 --render --dpi 120 --jobs 4',
              '# Reviewers open the listed full-size page PNGs and write their actual findings.',
              'python deliverables/te/scripts/collect-visual-qa.py --deliverables deliverables',
              'python deliverables/te/scripts/write-build-report.py --deliverables deliverables', '```', '',
              'The collector performs coverage checks only; it does not perform or substitute for visual inspection.', '',
              '## Engine and supporting tools', '', '| Tool | Exact reported version |', '|---|---|']
    lines += [f'| {key} | {value} |' for key, value in versions.items()]
    lines += ['', '## Fonts and layout', '',
              'Text uses the newly derived **OLP Telugu Serif** regular, bold, italic and bold-italic files. These merge the supplied Noto Serif Telugu outlines and shaping tables with the corresponding Noto Serif Latin coverage. Telugu outlines remain unchanged; the italic faces use the available regular or bold Telugu outlines alongside italic Latin. All three LaTeX text families select this covered serif family, avoiding broken script transitions at groups and mathematical text boxes. The new family name, retained copyright notices and embedded SIL OFL 1.1 license are documented in `te/fonts/DERIVATION_AND_LICENSE.md`; exact input/output hashes are in `records/build/composite-fonts.json`.', '',
              '`fontspec` is loaded with `no-math`, preserving the Open Logic mathematical alphabets and accents. The requested CM Bright sans-italic mathematical alphabet uses its actual Type 1 outlines through `hfbright.map`. No math glyph substitution is used to hide a missing character.', '',
              'The page is A4, with 18 mm left/right and 19/20 mm top/bottom margins. Table padding is 4 pt; contents fields accommodate long Telugu headings and three-digit page numbers. Emergency stretch is 3 em. Signed-formula prefixes expand beyond their 0.8 em minimum when a subscript needs more width. The current-English `maxwidth` wrapper is implemented with `adjustbox`, loaded before the upstream active exclamation-mark token machinery. Overfull-box repairs are build/layout changes; wording is not shortened to make a line fit.', '',
              '## Assembly, references and complete unit coverage', '',
              f"All 722 complete revised unit files retain their headers, comments and standalone document wrappers. For the single-file book, {sum(row['extraction']=='document_body' for row in manifest['units'])} wrapped units contribute the exact bytes between their document begin/end markers, and {sum(row['extraction']=='unwrapped_fragment' for row in manifest['units'])} unwrapped fragments contribute their whole bytes. Each such body occurs byte for byte exactly once in a `filecontents` block. The manifest separately records the complete revised raw-file SHA-256 and the extracted body SHA-256, byte position and length; these two hashes are not expected to be identical for a wrapped unit. Every body slice is verified against the assembled bytes, while every complete-file hash is checked against its review record. All 55 text tokens use the reviewed `s/S/p/P/a/A` forms from `records/early/reviewed_token_forms.json`; plural and article forms are not inferred by replacing singular strings.", '',
              'The real Open Logic import graph renders shared PL/FOL units in their respective contexts. Unvisited supplemental units are then included. Repeated imports and duplicate part/chapter headings are skipped only when they have already rendered; nonempty explanatory, editorial and exercise bodies remain available. Exercises print inline rather than depending on deferred import scopes.', '',
              'Every unit use has balanced begin/end markers in the log and deferred physical/logical page markers in the auxiliary data. Floats have separate markers that travel with the actual table or figure. `unit-pages.tsv` and `unit-rendering.json` preserve this evidence. A boundary page is not a claim that every item on that page belongs to the unit.', '',
              f"There are {len(floats)} zero-immediate-flow uses consisting of floating tables; their actual float pages are {', '.join(str(page) for page in sorted({page for row in floats for page in row['float_pages']}))}. The only zero-immediate-flow units without floats are {', '.join(row['unit_id'] for row in zero_body)}. They are pure import drivers with no explanatory or exercise body; the duplicated chapter heading and their imports have already rendered. There are no unentered or unbalanced units.", '',
              'OLP0643 has the isolated effective namespace `fol:axd:prv-olp0643:*`, with only noncolliding legacy aliases. The main provability-consistency unit retains its section, contradiction and exhaustive-provability targets. OLP0034 retains the exercise label `sfr:siz:red:prob:nat-nat`, used by the Turing-machine enumeration unit; the fully retained alternate exercise in OLP0040 receives `sfr:siz:red-alt:prob:nat-nat`. These target changes occur in the build adapter, not by dropping either body.', '',
              'The actual visual review of the 07:38:55 candidate exposed English words generated by cleveref in range, pair and capitalized references. The final build localizes both lowercase and uppercase reference names, uses an en dash for ranges, and Telugu మరియు for pair/list/group conjunctions. The earlier candidate’s log, metrics, page hashes and all four actual inspection reports remain under `records/build/attempt-20261128T073855/`. The minimal terminology corrections found during that review were separately amended and passed the refreshed 722-unit text gate before this final build. `generated-reference-language-check.json` records the final whole-PDF check for the identified numbered-reference patterns. Its sole remaining literal match, OLP0053’s citation postnote `Theorems 132–3` for Dedekind (1888), is retained original bibliographic locator metadata under the protected citation/provenance convention, as recorded in decision D027; it is not a generated cleveref label or an untranslated narrative sentence.', '',
              '## Conditional reader profile', '',
              'The complete source retains all conditional branches. This PDF uses one supplied default profile, with PL/FOL context changes and source-local choices. Primitive connective tags are enabled; incompatible defined-connective alternatives are not forced into the same printed calculus. Novice, mathematics, computer-science, philosophy, Turing-machine, lambda-calculus and all four proof-system material are enabled under the supplied defaults and recorded build selections.', '',
              f"Runtime observation records {conditional['choice_count']} conditional choices ({conditional['true_choices']} true and {conditional['false_choices']} false) and {conditional['state_count']} unit-boundary tag snapshots. Comma-separated tag lists use the upstream OR semantics. Static source guards are in `conditional-inventory.tsv`; actual branches, mutation sites and states are in `conditional-runtime.json`. Helper calls and boundary markers mean runtime counts need not equal literal source-guard counts.", '',
              'Both modal operators are active in the default reader. OLP0464 retains the original local `prvDiamond` false choice inside a proof; the enclosing group restores it before the subsequent rule/example units. The front-matter reader note states that the unprinted diamond cases are not thereby supplied with a complete proof, and that the modal-tableau chapter’s stated language limits remain applicable. All alternative profiles are available in the source; they have not all been independently compiled.', '',
              '## Actual final visual inspection', '',
              f"**{visual['inspected_page_count']} distinct physical pages** have actual full-size image-inspection evidence at {visual['dpi']} dpi with {visual['renderer']}. They include the start page of every one of the **84 chapters**, front matter, proof trees, rule/truth tables, the selected detailed proof/diagram stress pages, and bibliography. The reconciled records identify final PDF SHA-256 `{visual['pdf_sha256']}`. Rendering alone is not counted as inspection.", '',
              f"Of these pages, **{len(visual['carried_identical_image_pages'])}** retain the exact PNG bytes actually opened during the immediately preceding candidate’s review; their observations are carried only after SHA-256 equality was verified against the final rerender. **{len(visual['freshly_viewed_final_image_pages'])} changed images** received fresh full-size views. The immutable prior reports, per-entry prior PDF/page/time/report hashes, and `visual-image-bridge.json` make this distinction explicit. No changed image inherits an old observation. The final render directory used in this run was `{plan['output_directory']}`.", '',
              'The exact inspected physical pages are: **' + ', '.join(map(str, visual['inspected_pages'])) + '**.', '',
              'The per-page focus, observed result, inspector, actual inspection time, report path, rendered-image hash and fresh/carryover provenance are in `visual-inspections.tsv`. Chapter numbering, title, source unit and physical/logical page are in `chapter-pages.tsv`. Earlier provisional samples are kept under dated visual-QA filenames and are not counted toward the final gate.', '',
              'The stress sample includes the repaired OLP0310 set abstraction, expanded OLP0371 triangle proof, OLP0397 RM3 implication array, OLP0104 quantified tableaux, OLP0463 modal tableaux, OLP0459 Euclidean filtration figures, OLP0468 compactness argument, OLP0523–0528 sphere figures, OLP0560 recursion cases, OLP0639 Hilbert diagrams and proof, OLP0684 wide tableau, and OLP0032 pairing-function displays. The per-page records describe actual findings and corrections; the coverage count is not a claim that every one of the PDF’s pages received a separate visual review.', '',
              '## Final output hashes', '', '| File | SHA-256 |', '|---|---|']
    for label, key in [('Assembled `.tex`', 'assembled_sha256'), ('PDF', 'pdf_sha256'), ('Final-pass log', 'log_sha256')]:
        lines.append(f'| {label} | `{build[key]}` |')
    lines += ['', f"Reviewed token-form table SHA-256: `{manifest['token_forms_sha256']}`.", '',
              '## Loaded class and package versions', '',
              'These entries are read from the final log’s actual `listfiles` output. A file that supplies no version metadata is explicitly identified; its dependency provenance remains the supplied archive or the recorded package download.', '',
              '| Loaded file | Reported version |', '|---|---|']
    seen = set()
    for package in packages:
        key = package['file']
        if key in seen: continue
        seen.add(key)
        lines.append('| `' + key + '` | ' + package['reported_version'].replace('|', '\\|') + ' |')
    lines += ['', 'Further build decisions and their reasons are in `records/build/DECISIONS.md`.', '']
    (out / 'BUILD.md').write_text('\n'.join(lines), encoding='utf-8')
    decision_path = rec / 'DECISIONS.md'
    decisions = decision_path.read_text()
    decisions = decisions.replace('# Build decisions (run in progress)', '# Build decisions — completed final build', 1)
    marker = '\n\n## Final build and inspection completion\n'
    decisions = decisions.split(marker, 1)[0].rstrip()
    decisions += marker + '\nThe earlier provisional-build references above are historical records of development, not the final page counts or inspection claims. The definitive record is `BUILD.md`.\n\n'
    decisions += f"The final compilation completed at {build['date_utc']}, with all 722 matching revised units, {build['physical_pages']} pages, three XeLaTeX passes and one BibTeX run. The critical log gates, all-unit coverage gate and actual visual-inspection gate passed. {visual['inspected_page_count']} distinct final pages were inspected, covering all 84 chapter starts and the selected front-matter, proof/table/diagram and bibliography sample.\n\n"
    decisions += f"Final PDF SHA-256: `{build['pdf_sha256']}`. The source, log, assembly and attributed visual records identify their corresponding exact hashes. Alternative conditional profiles remain embedded but are not represented as separately built or inspected.\n"
    decision_path.write_text(decisions, encoding='utf-8')
    print('Wrote final BUILD.md from matched compilation and visual-inspection evidence.')

if __name__ == '__main__':
    main()
