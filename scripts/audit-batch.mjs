import fs from 'node:fs';
import {activeSourceTreatments,sourceTreatmentDispositions,retainedWithdrawalNotices,currentSourceCorrectionNoticeRange} from './source-treatment-state.mjs';
import path from 'node:path';
import crypto from 'node:crypto';
const root = path.resolve(import.meta.dirname,'..');
const state = path.join(root,'evidence');
fs.mkdirSync(path.join(root,'build'),{recursive:true});
const first = Number(process.argv[2] ?? 4), last = Number(process.argv[3] ?? 10);
const batch = process.argv[4] ?? '001';
const diagnostic = process.argv.includes('--diagnostic');
if(!Number.isInteger(first)||!Number.isInteger(last)||first<1||first>last||last>722||!/^\d{3,6}$/.test(batch))throw new Error('Invalid bounded batch');
const manifest = fs.readFileSync(path.join(state,'SOURCE_MANIFEST.jsonl'),'utf8').trim().split(/\r?\n/).map(JSON.parse);
const correctionsPath=path.join(state,'SOURCE_CORRECTIONS.jsonl');
const primaryCorrections=fs.existsSync(correctionsPath)?fs.readFileSync(correctionsPath,'utf8').trim().split(/\r?\n/).filter(Boolean).map(JSON.parse):[];
const corrections=activeSourceTreatments(primaryCorrections,root);
const withdrawalNotices=retainedWithdrawalNotices(primaryCorrections,sourceTreatmentDispositions(root));
const sha = x=>crypto.createHash('sha256').update(x).digest('hex');
const matches = (s,re)=>[...s.matchAll(re)].map(m=>m[0]);
const counts = a=>Object.fromEntries([...new Set(a)].sort().map(x=>[x,a.filter(y=>y===x).length]));
const same = (a,b)=>JSON.stringify(a)===JSON.stringify(b);
const stripTeXComments=s=>s.split('\n').map(line=>{
 for(let i=0;i<line.length;i++)if(line[i]==='%'){
  let backslashes=0;
  for(let j=i-1;j>=0&&line[j]==='\\';j--)backslashes++;
  if(backslashes%2===0)return line.slice(0,i);
 }
 return line;
}).join('\n');
const maskTextClauses=s=>{
 let out='',i=0;const nested=[];
 while(i<s.length){
  const textMatch=s.slice(i).match(/^\\(intertext|text|mbox|textrm|emph)\s*\{/);
  if(textMatch){
   i+=textMatch[0].length;let depth=1,start=i;
   while(i<s.length&&depth){if(s[i]==='{')depth++;else if(s[i]==='}')depth--;i++;}
   nested.push(matches(s.slice(start,i-1),/\$[^$]*\$/g));
  }else out+=s[i++];
 }
 return {masked:out,nested};
};
const protectedIds=s=>{
 const arity={olfileid:3,olchapter:2,ollabel:1,olref:1,oliflabeldef:1,olimport:1,olasset:1,label:1,ref:1,cite:1,citeyear:1,documentclass:1};
 const ids=[];
 for(const m of s.matchAll(/\\(olfileid|olchapter|ollabel|olref|oliflabeldef|olimport|olasset|label|ref|citeyear|cite|documentclass)(?![a-zA-Z])/g)){
  let at=m.index+m[0].length,token=m[0];
  const skip=()=>{while(/\s/.test(s[at]??'')&&at<s.length)at++;};
  skip();while(s[at]==='['){const end=s.indexOf(']',at);if(end<0)throw new Error('Unclosed option');token+=s.slice(at,end+1);at=end+1;skip();}
  for(let n=0;n<arity[m[1]];n++){if(s[at]!=='{')throw new Error('Missing ID argument');let start=at,depth=0;do{if(s[at]==='{')depth++;else if(s[at]==='}')depth--;at++;}while(depth&&at<s.length);token+=s.slice(start,at);skip();}
  // TeX treats CRLF and LF identically; compare protected identifiers after
  // normalizing only that transport-level distinction.
  ids.push(token.replace(/\r\n/g,'\n'));
 }
 return ids;
};
const blocks = s=>s.replace(/\r\n/g,'\n').trim().split(/\n\s*\n/);
const stripCorrections=s=>{
 let out='',at=0,ids=[];
 while(at<s.length){
  const start=s.indexOf('\\sourcecorrection',at);
  if(start<0){out+=s.slice(at);break;}
  out+=s.slice(at,start);let p=start+'\\sourcecorrection'.length;
  const take=()=>{while(/\s/.test(s[p]??''))p++;if(s[p]!=='{')throw new Error('Malformed source correction');let begin=++p,depth=1;while(p<s.length&&depth){if(s[p]==='{')depth++;else if(s[p]==='}')depth--;p++;}if(depth)throw new Error('Unclosed source correction');return s.slice(begin,p-1);};
  const id=take();take();ids.push(id);at=p;
 }
 return {core:out,ids};
};
const multisetDelta=(a,b)=>{
 const ca=counts(a),cb=counts(b),out=[];
 for(const key of Object.keys(ca).sort())for(let i=0;i<Math.max(0,ca[key]-(cb[key]??0));i++)out.push(key);
 return out;
};
const output=[];
for (const unit of manifest.filter(u=>u.order>=first&&u.order<=last)) {
 const s=fs.readFileSync(path.join(root,'upstream',unit.source_path),'utf8');
 if(sha(s)!==unit.source_sha256)throw new Error('Frozen source hash mismatch: '+unit.unit_id);
 const target=path.join(root,'translation',unit.source_path);
 const t=fs.readFileSync(target,'utf8');
 const stripped=stripCorrections(t);
 const declared=corrections.filter(c=>c.unit_id===unit.unit_id);
 const withdrawn=withdrawalNotices.filter(c=>c.unit_id===unit.unit_id);
 const privateTreatments=declared.filter(c=>c.current_treatment_disposition?.notice_policy==='private_evidence_only');
 for(const c of privateTreatments)currentSourceCorrectionNoticeRange(root,c);
 const readerNotices=declared.filter(c=>c.current_treatment_disposition?.notice_policy!=='private_evidence_only');
 if(!diagnostic&&!same([...stripped.ids].sort(),[...readerNotices,...withdrawn].map(c=>c.finding_id).sort()))throw new Error('Source correction ID mismatch '+unit.unit_id);
 const sb=blocks(s),tb=blocks(t);
 const ids= /\\(?:olfileid|ollabel|olref|oliflabeldef|olimport|olasset|label|ref|cite\w*)\s*(?:\[[^\]]*\])*\s*\{[^{}]*\}(?:\{[^{}]*\})*/g;
 const structural=/\\(?:begin|end)\{[^{}]*\}/g;
 const tokens=/!!\^?a?\{[^{}]+\}s?/g;
 // Target-language prose can move around math, so compare the multiset of
 // math atoms. Nested inline formulas inside masked prose clauses are
 // checked independently of the prose order and of the surrounding display.
 // A display opener must not be the second backslash in a tabular row break
 // such as `\\[2ex]`; otherwise the matcher swallows prose through the next
 // genuine display closer and reports a translation-language false delta.
 const mathRe=/\$[^$]*\$|(?<!\\)\\\[[\s\S]*?\\\]|\\begin\{(?:align\*?|multline\*?)\}[\s\S]*?\\end\{(?:align\*?|multline\*?)\}/g;
 const normalizeMath=x=>x.replace(/\\vec\s+([A-Za-z])/g,'\\vec{$1}').replace(/otherwise/g,'').replace(/\s/g,'');
 const normalizeNested=x=>{
  const atom=normalizeMath(x);
  const sharedRelation=/^\$([A-Za-z](?:_[A-Za-z0-9{}]+)?),([A-Za-z](?:_[A-Za-z0-9{}]+)?)(\\in|\\notin|<=|>=|<|>|=)(.+)\$$/.exec(atom);
  return sharedRelation?[`$${sharedRelation[1]}$`,`$${sharedRelation[2]}${sharedRelation[3]}${sharedRelation[4]}$`]:[atom];
 };
 // Preserve the frozen legacy math-delta attestations through OLP-0576.
 // New units ignore TeX comments so an unmatched dollar in a comment cannot
 // absorb live translated prose into a spurious math atom.
 const math = text=>{const {masked,nested}=maskTextClauses(unit.order<=576?text:stripTeXComments(text));return [
  ...matches(masked,mathRe).map(normalizeMath),
  ...nested.flatMap(group=>[...new Set(group.flatMap(normalizeNested))])
 ];};
 const sm=math(s),tm=math(stripped.core);
 const sourceOnly=multisetDelta(sm,tm),targetOnly=multisetDelta(tm,sm);
 const expectedSourceOnly=declared.flatMap(c=>c.expected_core_math_delta.source_only).sort();
 const expectedTargetOnly=declared.flatMap(c=>c.expected_core_math_delta.target_only).sort();
 const record={unit_id:unit.unit_id,source_path:unit.source_path,source_sha256:sha(Buffer.from(s)),translation_sha256:sha(Buffer.from(t)),source_blocks:sb.length,target_blocks:tb.length,paragraph_alignment:sb.length===tb.length,structure_match:same(counts(matches(s,structural)),counts(matches(t,structural))),identifiers_source:matches(s,ids),identifiers_target_core:matches(stripped.core,ids),tokens_source:counts(matches(s,tokens)),tokens_target:counts(matches(t,tokens)),math_source:sm,math_target_core:tm,math_exact_multiset_match:same(counts(sm),counts(tm)),math_delta_source_only:sourceOnly,math_delta_target_only:targetOnly,declared_source_correction_ids:stripped.ids,math_declared_source_correction_match:same(sourceOnly,expectedSourceOnly)&&same(targetOnly,expectedTargetOnly),math_multiset_match:same(counts(sm),counts(tm))||(declared.length>0&&same(sourceOnly,expectedSourceOnly)&&same(targetOnly,expectedTargetOnly)),telugu_chars:matches(t,/[\u0C00-\u0C7F]/g).length,unicode_replacement_char:t.includes('\uFFFD'),unpaired_surrogate:/[\uD800-\uDFFF]/u.test(t),blocks:sb.map((b,i)=>({index:i+1,source_start:b.slice(0,110),target_start:tb[i]?.slice(0,110)}))};
 const sourceStructure=matches(s,structural),targetStructure=matches(stripped.core,structural);
 record.structure_delta_source_only=multisetDelta(sourceStructure,targetStructure);
 record.structure_delta_target_only=multisetDelta(targetStructure,sourceStructure);
 const expectedStructureSourceOnly=declared.flatMap(c=>c.expected_structure_delta?.source_only??[]).sort();
 const expectedStructureTargetOnly=declared.flatMap(c=>c.expected_structure_delta?.target_only??[]).sort();
 record.structure_exact_match=record.structure_match;
 record.structure_match=same(record.structure_delta_source_only,expectedStructureSourceOnly)
   && same(record.structure_delta_target_only,expectedStructureTargetOnly);
 const tokenDelta = (first, second) => multisetDelta(matches(first, tokens), matches(second, tokens));
 const tokenSourceOnly = declared.flatMap(c => c.expected_token_delta?.source_only ?? []).sort();
 const tokenTargetOnly = declared.flatMap(c => c.expected_token_delta?.target_only ?? []).sort();
 record.token_delta_source_only = tokenDelta(s, stripped.core);
 record.token_delta_target_only = tokenDelta(stripped.core, s);
 record.token_parity = same(record.token_delta_source_only, tokenSourceOnly)
   && same(record.token_delta_target_only, tokenTargetOnly);
 record.active_source_treatment_ids=declared.map(c=>c.finding_id);
 record.retained_withdrawal_notice_ids=withdrawn.map(c=>c.finding_id);
 record.protected_source=protectedIds(s);record.protected_target_core=protectedIds(stripped.core);
 record.protected_identifier_exact_match=same(record.protected_source,record.protected_target_core);
 record.protected_identifier_delta_source_only=multisetDelta(record.protected_source,record.protected_target_core);
 record.protected_identifier_delta_target_only=multisetDelta(record.protected_target_core,record.protected_source);
 const expectedProtectedSourceOnly=declared.flatMap(c=>c.expected_protected_identifier_delta?.source_only??[]).sort();
 const expectedProtectedTargetOnly=declared.flatMap(c=>c.expected_protected_identifier_delta?.target_only??[]).sort();
 record.protected_identifier_declared_source_correction_match=same(record.protected_identifier_delta_source_only,expectedProtectedSourceOnly)&&same(record.protected_identifier_delta_target_only,expectedProtectedTargetOnly);
 record.protected_identifier_parity=record.protected_identifier_exact_match||(declared.length>0&&record.protected_identifier_declared_source_correction_match);
 output.push(record);
}
fs.writeFileSync(path.join(root,'build','BATCH-'+batch+'-STRUCTURAL-QA.json'),JSON.stringify({schema:'telugu-openlogic-batch-qa/1',generated_utc:new Date().toISOString(),note:'Diagnostic, not semantic proof or release acceptance. All mismatches require adjudication. Legacy math deltas through OLP-0576 retain their frozen parser; later units mask TeX comments. Text/intertext/mbox/textrm/emph prose is masked; nested inline math is compared per clause independently of language-specific word order.',units:output},null,2)+'\n');
for(const r of output) console.log(JSON.stringify({unit:r.unit_id,blocks:[r.source_blocks,r.target_blocks],structure:r.structure_match,tokens:r.token_parity,identifiers:r.protected_identifier_parity,math:r.math_multiset_match}));
for(const r of output.filter(x=>!x.paragraph_alignment)) console.log(JSON.stringify({unit:r.unit_id,blocks:r.blocks}));
if(!diagnostic&&(output.length!==last-first+1||output.some(r=>!r.paragraph_alignment||!r.structure_match||!r.token_parity||!r.protected_identifier_parity||!r.math_multiset_match||r.unicode_replacement_char||r.unpaired_surrogate)))throw new Error('Structural QA failed');
