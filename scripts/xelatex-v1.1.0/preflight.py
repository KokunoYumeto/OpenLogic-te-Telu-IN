#!/usr/bin/env python3
"""Inspect actual revised unit bytes for token contracts and conditional content.

This is build preflight, not semantic review. All units, including conditional
alternatives, remain in the single-file body ledger. Runtime choices are recorded
separately by build-graph.tex; static occurrence does not imply execution.
"""
from pathlib import Path
import argparse,csv,datetime,hashlib,json,re,collections

def sha(b):return hashlib.sha256(b).hexdigest()
def without_comments(s):return re.sub(r'(?<!\\)%[^\n]*',lambda m:' '*len(m[0]),s)
def group(s,start,left='{',right='}'):
 while start<len(s) and s[start].isspace():start+=1
 if start>=len(s) or s[start]!=left:return None
 depth=1;i=start+1
 while i<len(s):
  if s[i]=='\\':i+=2;continue
  if s[i]==left:depth+=1
  elif s[i]==right:
   depth-=1
   if depth==0:return s[start+1:i],i+1
  i+=1
 return None

def main():
 p=argparse.ArgumentParser();p.add_argument('--source',type=Path,required=True);p.add_argument('--deliverables',type=Path,required=True);p.add_argument('--provisional',action='store_true');a=p.parse_args()
 out=a.deliverables;records=out/'records/build';records.mkdir(parents=True,exist_ok=True)
 tokens=json.loads((out/'records/early/reviewed_token_forms.json').read_text())['tokens'];units=[];issues=[];guards=[];mutations=[];shadow_tokens=[];resolved_suffixes=[]
 suffix_exceptions_path=records/'token-suffix-exceptions.json'
 suffix_exceptions=json.loads(suffix_exceptions_path.read_text()) if suffix_exceptions_path.exists() else []
 rows=list(csv.DictReader((a.source/'UNITS.tsv').open(),delimiter='\t'))
 for row in rows:
  u=row['unit'];rel=row['path below content/'];path=out/'te/translation/content'/rel;review=out/'records/units'/(u+'.json')
  if not path.exists():units.append({'unit':u,'path':rel,'exists':False});continue
  raw=path.read_bytes();text=without_comments(raw.decode());rec=json.loads(review.read_text()) if review.exists() else {}
  checked=rec.get('status')=='revised and checked' and rec.get('sha256')==sha(raw) and rec.get('sentence_comparison_asserted') is True
  units.append({'unit':u,'path':rel,'exists':True,'sha256':sha(raw),'matching_completed_review':checked})
  def issue(kind,m,detail):issues.append({'unit':u,'path':rel,'line':text[:m.start()].count('\n')+1,'kind':kind,'detail':detail})
  shadow=[]
  for tm in re.finditer(r'\\tetoken\b',text):
   first=group(text,tm.end());second=group(text,first[1]) if first else None
   if second:shadow.append((first[1],second[1]))
  for m in re.finditer(r'\\(usetoken|printtoken|article|Article)\b',text):
   one=group(text,m.end())
   if not one:issue('malformed-token-command',m,m[0]);continue
   if m[1] in ('usetoken','printtoken'):
    two=group(text,one[1]);key=two[0] if two else None;end=two[1] if two else one[1]
    if one[0] not in 'sSpPaA' or len(one[0])!=1:issue('invalid-token-selector',m,one[0])
   else:key=one[0];end=one[1]
   if key not in tokens:issue('unknown-token-key',m,str(key))
   suffix=re.match(r'[\u0c00-\u0c7f]+',text[end:])
   if suffix:
    exception=next((x for x in suffix_exceptions if (x['unit'],x['command'],x['selector'],x['key'],x['suffix'])==(u,m[1],one[0],key,suffix[0])),None)
    actual=tokens.get(key,{}).get(one[0],'')+suffix[0]
    if exception and actual==exception['expected_expansion']:
     resolved_suffixes.append({'unit':u,'path':rel,'line':text[:m.start()].count('\n')+1,'source':text[m.start():end]+suffix[0],'verified_expansion':actual,'decision':exception['decision'],'evidence_record':'records/build/token-suffix-exceptions.json'})
    else:issue('raw-Telugu-token-suffix',m,text[m.start():end]+suffix[0])
  for m in re.finditer(r'!!\^?a?\s*\{([^{}]*)\}',text):
   key=' '.join(m[1].split())
   if key not in tokens:
    if any(start<=m.start()<end for start,end in shadow):shadow_tokens.append({'unit':u,'key':key,'line':text[:m.start()].count('\n')+1})
    else:issue('unknown-shorthand-token-key',m,key)
  pattern=r'\\(?:(iftag|tagitem|tagtrue|tagfalse|tagprob)\b|begin\s*\{(tagblock|tagenumerate|probtag)\})'
  for m in re.finditer(pattern,text):
   cmd=m[1] or m[2];pos=m.end();outer=None
   if cmd=='tagprob':
    optional=group(text,pos,'[',']')
    if optional:outer=optional[0];pos=optional[1]
   arg=group(text,pos)
   if not arg:issue('unparsed-tag-command',m,cmd);continue
   item={'unit':u,'path':rel,'line':text[:m.start()].count('\n')+1,'command':cmd,'tags':arg[0]}
   if outer:item['outer_tags']=outer
   (mutations if cmd in ('tagtrue','tagfalse') else guards).append(item)
 summary={'date_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'token_forms_sha256':sha((out/'records/early/reviewed_token_forms.json').read_bytes()),'unit_count':len(rows),'existing_overrides':sum(x['exists'] for x in units),'matching_completed_reviews':sum(x.get('matching_completed_review',False) for x in units),'issues':issues,'verified_raw_suffix_cases':resolved_suffixes,'discarded_tetoken_unknown_keys':shadow_tokens,'discarded_tetoken_unknown_key_count':len(shadow_tokens),'issue_counts':dict(collections.Counter(x['kind'] for x in issues)),'guard_occurrences':len(guards),'guard_units':len({x['unit'] for x in guards}),'tag_mutations':mutations,'conditional_policy':'All 722 unit bodies and all alternative branches remain byte-exact in the assembly. The supplied source default profile selects conditional branches by OR over tag lists. Runtime guard decisions are logged; this does not claim validation of unselected profiles. probtag remains an inline problem environment in this build. Comments remain unchanged and are not treated as reader-visible output.','units':units,'guards':guards}
 (records/'preflight.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n')
 with (records/'conditional-inventory.tsv').open('w',newline='',encoding='utf-8') as f:
  w=csv.DictWriter(f,fieldnames=['unit','path','line','command','tags','outer_tags'],delimiter='\t');w.writeheader();w.writerows(guards+mutations)
 print(json.dumps({k:v for k,v in summary.items() if k not in ['units','guards','conditional_policy','discarded_tetoken_unknown_keys']},ensure_ascii=False,indent=2))
 if not a.provisional and (issues or summary['matching_completed_reviews']!=722):raise SystemExit('Preflight requires 722 exact reviewed overrides and no unresolved token/guard issues.')
if __name__=='__main__':main()
