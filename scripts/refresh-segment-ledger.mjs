import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
import {activeSourceTreatments} from './source-treatment-state.mjs';

const root = path.resolve(import.meta.dirname, '..');
const args = process.argv.slice(2);
const writeMode = args.includes('--write');
const positional = args.filter(arg => arg !== '--write');
const first = Number(positional[0] ?? 11);
const last = Number(positional[1] ?? 137);
const ledgerPath = path.resolve(positional[2] ?? path.join(root, 'evidence', 'SEGMENT_CANON_USE.jsonl'));

if (!Number.isInteger(first) || !Number.isInteger(last) || first < 1 || last > 722 || first > last) {
  throw new Error('Usage: node scripts/refresh-segment-ledger.mjs FIRST LAST [LEDGER_PATH] [--write]');
}

const sha = value => crypto.createHash('sha256').update(value).digest('hex');
const normalize = value => value.replace(/\r\n/g, '\n');
const manifest = fs.readFileSync(path.join(root, 'evidence', 'SOURCE_MANIFEST.jsonl'), 'utf8')
  .trim().split(/\r?\n/).map(JSON.parse);
const manifestByUnit = new Map(manifest.map(unit => [unit.unit_id, unit]));
const correctionsPath = path.join(path.dirname(ledgerPath), 'SOURCE_CORRECTIONS.jsonl');
const ledgerRelative = path.relative(root, ledgerPath);
const privateLedger = ledgerRelative.startsWith('..' + path.sep) || path.isAbsolute(ledgerRelative);
const corrections = activeSourceTreatments(fs.readFileSync(correctionsPath, 'utf8')
  .trim().split(/\r?\n/).map(JSON.parse),root)
  .filter(correction => privateLedger || !correction.current_treatment_disposition?.established_fix);
const correctionsByUnit = new Map();
for (const correction of corrections) {
  const unitCorrections = correctionsByUnit.get(correction.unit_id) ?? [];
  unitCorrections.push(correction);
  correctionsByUnit.set(correction.unit_id, unitCorrections);
}
const originalLines = fs.readFileSync(ledgerPath, 'utf8').trim().split(/\r?\n/);
const records = originalLines.map(JSON.parse);

function sourceRanges(locator) {
  const match = locator?.match(/^lines?\s+((?:\d+(?:-\d+)?(?:\s*(?:,\s*|and\s+))?)+)/iu);
  if (!match) return [];
  return [...match[1].matchAll(/(\d+)(?:-(\d+))?/gu)].map(item => ({
    start: Number(item[1]),
    end: Number(item[2] ?? item[1]),
  }));
}

function correctionIdsForBlock(unit, sourceBlock, targetBlock) {
  const macroIds = new Set(
    [...targetBlock.block.matchAll(/\\sourcecorrection\{([^{}]+)\}/gu)].map(match => match[1]),
  );
  const unitCorrections = correctionsByUnit.get(unit.unit_id) ?? [];
  const mappedIds = unitCorrections
    .filter(correction => {
      if (macroIds.has(correction.finding_id)) return true;
      if (correction.source_path !== unit.source_path) return false;
      const disposition = correction.current_treatment_disposition;
      if (disposition?.notice_policy === 'private_evidence_only'
          && disposition.current_target_anchor
          && targetBlock.block.includes(disposition.current_target_anchor)) return true;
      return sourceRanges(correction.source_locator).some(range =>
        range.start <= sourceBlock.endLine && sourceBlock.startLine <= range.end,
      );
    })
    .map(correction => correction.finding_id);
  return [...new Set([...mappedIds, ...macroIds])];
}

function blocksWithSpans(raw) {
  const normalized = normalize(raw);
  const blocks = normalized.trim().split(/\n\s*\n/);
  let cursor = 0;
  return blocks.map(block => {
    const start = normalized.indexOf(block, cursor);
    if (start < 0) throw new Error('Could not locate aligned block');
    const startLine = 1 + normalized.slice(0, start).split('\n').length - 1;
    const endLine = startLine + block.split('\n').length - 1;
    cursor = start + block.length;
    return { block, startLine, endLine };
  });
}

const changed = [];
const unitSummaries = [];
for (let order = first; order <= last; order += 1) {
  const unitId = `OLP-${String(order).padStart(4, '0')}`;
  const unit = manifestByUnit.get(unitId);
  if (!unit) throw new Error(`Missing manifest unit ${unitId}`);
  const indexes = records.map((record, index) => record.unit_id === unitId ? index : -1).filter(index => index >= 0);
  if (!indexes.length) throw new Error(`No segment records for ${unitId}`);
  const sourceRaw = fs.readFileSync(path.join(root, 'upstream', unit.source_path), 'utf8');
  const targetRaw = fs.readFileSync(path.join(root, 'translation', unit.source_path), 'utf8');
  const sourceBlocks = blocksWithSpans(sourceRaw);
  const targetBlocks = blocksWithSpans(targetRaw);
  if (sourceBlocks.length !== indexes.length || targetBlocks.length !== indexes.length) {
    throw new Error(`${unitId}: ledger/source/target block counts ${indexes.length}/${sourceBlocks.length}/${targetBlocks.length}`);
  }
  indexes.forEach((recordIndex, i) => {
    const record = records[recordIndex];
    const expectedId = `${unitId}-B${String(i + 1).padStart(3, '0')}`;
    if (record.segment_id !== expectedId) throw new Error(`${unitId}: expected ${expectedId}, got ${record.segment_id}`);
    const refreshed = {
      ...record,
      source_unit_sha256: sha(Buffer.from(sourceRaw)),
      translation_unit_sha256: sha(Buffer.from(targetRaw)),
      source_start_line: sourceBlocks[i].startLine,
      source_end_line: sourceBlocks[i].endLine,
      target_start_line: targetBlocks[i].startLine,
      target_end_line: targetBlocks[i].endLine,
      source_segment_sha256: sha(sourceBlocks[i].block),
      translation_segment_sha256: sha(targetBlocks[i].block),
      source_corrections: correctionIdsForBlock(unit, sourceBlocks[i], targetBlocks[i]),
    };
    const nextLine = JSON.stringify(refreshed);
    if (nextLine !== originalLines[recordIndex]) changed.push({ recordIndex, oldLine: originalLines[recordIndex], nextLine });
  });
  unitSummaries.push({ unit_id: unitId, segments: indexes.length, source_blocks: sourceBlocks.length, target_blocks: targetBlocks.length });
}

process.stderr.write(JSON.stringify({ ledger: ledgerPath, first, last, units: unitSummaries.length, records: unitSummaries.reduce((n, unit) => n + unit.segments, 0), changed_records: changed.length }) + '\n');
if (!changed.length) process.exit(0);
if (writeMode) {
  const refreshedLines = [...originalLines];
  for (const item of changed) refreshedLines[item.recordIndex] = item.nextLine;
  fs.writeFileSync(ledgerPath, `${refreshedLines.join('\n')}\n`, 'utf8');
  process.stderr.write(JSON.stringify({ wrote: ledgerPath, changed_records: changed.length }) + '\n');
  process.exit(0);
}
process.stdout.write('*** Begin Patch\n');
process.stdout.write(`*** Update File: ${ledgerPath}\n`);
for (const item of changed) {
  process.stdout.write('@@\n');
  process.stdout.write(`-${item.oldLine}\n`);
  process.stdout.write(`+${item.nextLine}\n`);
}
process.stdout.write('*** End Patch\n');
