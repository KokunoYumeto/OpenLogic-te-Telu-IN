#!/usr/bin/env python3
"""Combine actual, attributed page inspections for one exact final PDF.

This tool does not inspect pages. It only checks the coverage of the individual
reviewers' records against the rendered-page plan and actual chapter manifest.
"""
from pathlib import Path
import argparse, csv, datetime, hashlib, json

NAME = 'openlogic-te-Telu-IN-direct-LaTeX-OLP0722'

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--deliverables', type=Path, required=True)
    parser.add_argument('--allow-incomplete', action='store_true')
    args = parser.parse_args()
    out = args.deliverables.resolve()
    records = out / 'records/build'
    digest = sha(out / 'te' / (NAME + '.pdf'))
    plan = json.loads((records / 'visual-plan.json').read_text())
    bridge = json.loads((records / 'visual-image-bridge.json').read_text())
    chapters = json.loads((records / 'chapter-pages.json').read_text())
    assert plan['pdf_sha256'] == chapters['pdf_sha256'] == digest, 'Stale visual plan or chapter manifest.'
    planned = {int(row['physical_page']): row for row in plan['pages']}
    entries, reports = [], []
    for path in sorted(records.glob('visual-qa-final-*.json')):
        report = json.loads(path.read_text())
        assert report['pdf_sha256'] == digest, 'Inspection belongs to another PDF: ' + str(path)
        inspector = report['inspector']
        inspected_at = report['inspected_at_utc']
        assert inspector and inspected_at
        for item in report['inspections']:
            page = int(item['page'])
            assert page in planned, 'Inspection is not in the current rendered plan: ' + str(page)
            assert item['result'].strip(), 'Missing actual finding.'
            assert item['image_sha256'] == planned[page]['image_sha256'], 'Inspection image differs from final render.'
            mode = item.get('evidence_mode', 'fresh full-size image view')
            prior_keys = ['prior_pdf_sha256', 'prior_page', 'prior_report', 'prior_report_sha256', 'prior_inspected_at_utc', 'prior_plan', 'prior_plan_sha256']
            provenance = {key: item.get(key, '') for key in prior_keys}
            if mode == 'exact-image-sha256 carryover':
                previous_path = out / item['prior_report']
                assert sha(previous_path) == item['prior_report_sha256'], 'Prior inspection record changed.'
                previous = json.loads(previous_path.read_text())
                assert previous['pdf_sha256'] == item['prior_pdf_sha256']
                prior = next(row for row in previous['inspections'] if row['page'] == item['prior_page'])
                prior_plan_path = previous_path.parent / 'visual-plan.json'
                assert sha(prior_plan_path) == bridge['prior_plan_sha256'], 'Prior rendered-page plan changed.'
                prior_plan = json.loads(prior_plan_path.read_text())
                assert prior_plan['pdf_sha256'] == previous['pdf_sha256']
                prior_render = next(row for row in prior_plan['pages'] if row['physical_page'] == item['prior_page'])
                # Some original reports identify exact PDF+page, while the same-run
                # immutable render plan supplies the per-image hash.
                assert prior.get('image_sha256', prior_render['image_sha256']) == prior_render['image_sha256'] == item['image_sha256'], 'Carryover PNG is not identical.'
                provenance['prior_plan'] = str(prior_plan_path.relative_to(out))
                provenance['prior_plan_sha256'] = sha(prior_plan_path)
                assert prior['result'] == item['result'], 'Carryover observation was rewritten.'
                actual_time = item['prior_inspected_at_utc']
            else:
                actual_time = item.get('inspected_at_utc', inspected_at)
            entries.append(dict(page=page, inspector=inspector, inspected_at_utc=actual_time,
                                focus=item['focus'], result=item['result'],
                                image_sha256=planned[page].get('image_sha256'),
                                evidence_mode=mode, **provenance,
                                report=str(path.relative_to(out))))
        reports.append(dict(file=str(path.relative_to(out)), sha256=sha(path),
                            inspector=inspector, inspection_entries=len(report['inspections'])))
    seen = {row['page'] for row in entries}
    chapter_pages = {row['physical_page'] for row in chapters['chapters']}
    missing_chapters = sorted(chapter_pages - seen)
    missing_planned = sorted(planned.keys() - seen)
    result = dict(pdf_sha256=digest, page_numbering='physical, one-based',
                  collected_at_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),
                  inspection_method='Full-size rendered page images opened by the named reviewers. Prior actual observations transfer only when old and final PNG SHA-256 values are identical, with immutable prior-report provenance. Changed images require fresh views. This collector only verifies the evidence and coverage.',
                  renderer=plan.get('render_engine'), dpi=plan.get('dpi'), source_reports=reports,
                  inspected_page_count=len(seen), inspected_pages=sorted(seen),
                  carried_identical_image_pages=sorted({row['page'] for row in entries if row['evidence_mode']=='exact-image-sha256 carryover'}),
                  freshly_viewed_final_image_pages=sorted({row['page'] for row in entries if row['evidence_mode']!='exact-image-sha256 carryover'}),
                  chapter_count=chapters['chapter_count'],
                  chapters_with_start_page_inspected=sum(row['physical_page'] in seen for row in chapters['chapters']),
                  missing_chapter_start_pages=missing_chapters,
                  missing_planned_pages=missing_planned,
                  all_required_pages_inspected=not missing_chapters and not missing_planned,
                  inspections=sorted(entries, key=lambda row: (row['page'], row['inspector'])))
    (records / 'visual-qa.json').write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n')
    with (records / 'visual-inspections.tsv').open('w', encoding='utf-8', newline='') as handle:
        writer = csv.DictWriter(handle, fieldnames=['page', 'inspector', 'inspected_at_utc', 'focus', 'result', 'image_sha256', 'evidence_mode', 'prior_pdf_sha256', 'prior_page', 'prior_report', 'prior_report_sha256', 'prior_inspected_at_utc', 'prior_plan', 'prior_plan_sha256', 'report'], delimiter='\t')
        writer.writeheader()
        writer.writerows(result['inspections'])
    for chapter in chapters['chapters']:
        chapter['inspection_status'] = 'Full-size rendered page inspected; see visual-inspections.tsv.' if chapter['physical_page'] in seen else 'pending actual rendered-page inspection'
    chapters['note'] = 'Physical starts are actual deferred chapter-heading markers. Inspection status is reconciled against attributed final-PDF records; any prior actual observation is carried only across byte-identical rendered PNGs with explicit source-report provenance.'
    (records / 'chapter-pages.json').write_text(json.dumps(chapters, ensure_ascii=False, indent=2) + '\n')
    with (records / 'chapter-pages.tsv').open('w', encoding='utf-8', newline='') as handle:
        writer = csv.DictWriter(handle, fieldnames=['number', 'part', 'chapter', 'unit', 'path', 'title', 'logical_page', 'physical_page', 'inspection_status'], delimiter='\t')
        writer.writeheader()
        writer.writerows(chapters['chapters'])
    print(json.dumps({key: value for key, value in result.items() if key not in {'inspections', 'source_reports', 'inspected_pages'}}, ensure_ascii=False, indent=2))
    if not args.allow_incomplete and not result['all_required_pages_inspected']:
        raise SystemExit('Actual page-inspection coverage is incomplete.')

if __name__ == '__main__':
    main()
