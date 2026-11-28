#!/usr/bin/env python3
"""Carry actual prior inspections only across verified identical PNG bytes.

This script never inspects a page. Changed or previously uninspected images are
assigned for a fresh full-size view. The prior reports remain immutable evidence.
"""
from pathlib import Path
import argparse, datetime, hashlib, json

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def main():
    p = argparse.ArgumentParser()
    p.add_argument('--deliverables', type=Path, required=True)
    p.add_argument('--prior-records', type=Path, required=True)
    p.add_argument('--prior-images', type=Path, required=True)
    a = p.parse_args()
    out = a.deliverables.resolve()
    records = out / 'records/build'
    previous = a.prior_records.resolve()
    old_plan = json.loads((previous / 'visual-plan.json').read_text())
    plan = json.loads((records / 'visual-plan.json').read_text())
    new_images = Path(plan['output_directory'])
    old_pages = {row['physical_page']: row for row in old_plan['pages']}
    pages = {row['physical_page']: row for row in plan['pages']}
    timestamp = datetime.datetime.now(datetime.timezone.utc).isoformat()
    bridge = dict(created_at_utc=timestamp, prior_pdf_sha256=old_plan['pdf_sha256'],
                  pdf_sha256=plan['pdf_sha256'],
                  criterion='Exact SHA-256 equality of old and new Poppler PNG bytes, with an actual attributed prior inspection. No visual inference from source or PDF equality.',
                  prior_plan_sha256=sha(previous / 'visual-plan.json'),
                  current_plan_sha256=sha(records / 'visual-plan.json'), reviewers=[])
    for reviewer in ['root', 'early', 'middle', 'build']:
        old_path = previous / f'visual-qa-final-{reviewer}.json'
        old = json.loads(old_path.read_text())
        assert old['pdf_sha256'] == old_plan['pdf_sha256']
        witnessed = {}
        for item in old['inspections']:
            page = int(item['page'])
            image_path = a.prior_images / old_pages[page]['image']
            digest = sha(image_path)
            assert digest == old_pages[page]['image_sha256']
            assert item.get('image_sha256', digest) == digest
            witnessed.setdefault(digest, []).append(item)
        assignment = json.loads((records / f'visual-assignment-{reviewer}.json').read_text())
        carried, pending = [], []
        for row in assignment['pages']:
            page = int(row['page'])
            digest = sha(new_images / pages[page]['image'])
            assert digest == pages[page]['image_sha256']
            candidates = witnessed.get(digest, [])
            if candidates:
                prior = next((item for item in candidates if item['page'] == page), candidates[0])
                current = dict(prior)
                current.update(page=page, focus=row['focus'], image=row['image'],
                               image_sha256=digest,
                               evidence_mode='exact-image-sha256 carryover',
                               prior_pdf_sha256=old['pdf_sha256'], prior_page=prior['page'],
                               prior_report=str(old_path.relative_to(out)),
                               prior_report_sha256=sha(old_path),
                               prior_inspected_at_utc=prior.get('inspected_at_utc', old['inspected_at_utc']))
                carried.append(current)
            else:
                pending.append(dict(row, image_sha256=digest,
                                    reason='Changed PNG bytes or no matching actual prior inspection; fresh full-size view required.'))
        report = dict(pdf_sha256=plan['pdf_sha256'], inspector=old['inspector'],
                      inspected_at_utc=old['inspected_at_utc'],
                      reconciled_at_utc=timestamp,
                      status='Exact-image carryover reconciled; pending pages still require fresh inspection.' if pending else 'All assigned images have actual prior inspections of byte-identical PNGs.',
                      scope='Carried entries retain their actual prior inspection time and source report; no changed image is counted as inspected.',
                      inspections=carried)
        (records / f'visual-qa-final-{reviewer}.json').write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n')
        task = dict(pdf_sha256=plan['pdf_sha256'], reviewer=reviewer,
                    carried_pages=[row['page'] for row in carried],
                    fresh_inspection_required=pending,
                    report=f'records/build/visual-qa-final-{reviewer}.json')
        (records / f'visual-reinspection-{reviewer}.json').write_text(json.dumps(task, ensure_ascii=False, indent=2) + '\n')
        bridge['reviewers'].append(dict(reviewer=reviewer, carried_pages=task['carried_pages'],
                                       fresh_pages=[row['page'] for row in pending],
                                       prior_report=str(old_path.relative_to(out)), prior_report_sha256=sha(old_path)))
    bridge['carried_page_count'] = sum(len(r['carried_pages']) for r in bridge['reviewers'])
    bridge['fresh_page_count'] = sum(len(r['fresh_pages']) for r in bridge['reviewers'])
    (records / 'visual-image-bridge.json').write_text(json.dumps(bridge, ensure_ascii=False, indent=2) + '\n')
    print(json.dumps(bridge, ensure_ascii=False, indent=2))

if __name__ == '__main__':
    main()
