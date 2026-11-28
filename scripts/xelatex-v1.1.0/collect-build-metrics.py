#!/usr/bin/env python3
"""Read actual XeLaTeX log/aux records; never infer semantic audit completion."""
from pathlib import Path
import argparse,csv,hashlib,json,re

NAME='openlogic-te-Telu-IN-direct-LaTeX-OLP0722'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def main():
 p=argparse.ArgumentParser();p.add_argument('--run',type=Path,required=True);p.add_argument('--deliverables',type=Path,required=True);a=p.parse_args()
 out=a.deliverables.resolve();records=out/'records/build';records.mkdir(parents=True,exist_ok=True)
 s=(a.run/(NAME+'.log')).read_text(errors='replace');aux=(a.run/(NAME+'.aux')).read_text(errors='replace')
 # Preserve the actual loaded class/package metadata, including packages whose
 # source supplies no version string. The complete file list remains in the log.
 filelist=s.split('*File List*',1)[1].split(' ***********',1)[0] if '*File List*' in s else ''
 packages=[]
 for line in filelist.splitlines():
  m=re.match(r'\s*(\S+\.(?:sty|cls|clo|ldf|def|fd))\s*(.*)$',line)
  if m:packages.append({'file':m[1],'reported_version':m[2].strip() or 'No version string supplied in the loaded file.'})
 with (records/'package-versions.tsv').open('w',newline='',encoding='utf-8') as f:
  w=csv.DictWriter(f,fieldnames=['file','reported_version'],delimiter='\t');w.writeheader();w.writerows(packages)
 # TeX's legacy max_print_line wraps even inside control words/numbers.
 # Join only lines beginning with our marker and their continuation through
 # the terminal SHIPPED field; never let a failed match consume another marker.
 lines=s.splitlines();marker_lines=[]
 for i,line in enumerate(lines):
  if not line.startswith(('OLPUNIT-BEGIN ','OLPUNIT-END ')):continue
  joined=line;j=i+1
  while not re.search(r'SHIPPED=\d+',joined) and j<len(lines) and j<i+4:
   if lines[j].startswith('OLPUNIT-'):break
   joined+=lines[j];j+=1
  marker_lines.append(joined)
 marker_text='\n'.join(marker_lines)
 manifest=json.loads((out/'te/direct-LaTeX-ASSEMBLY.json').read_text());units={x['unit_id']:x for x in manifest['units']}
 runs={}
 for kind,u,run,rest,ships in re.findall(r'OLPUNIT-(BEGIN|END) (OLP-\d+) RUN=(\d+)(.*?)SHIPPED=(\d+)',marker_text):
  h=re.search(r'HEIGHT=([\d.]+)pt',rest);page=re.search(r'PAGE=(\S+)',rest)
  record=runs.setdefault((u,int(run)),{'unit_id':u,'run':int(run),'pages':[]})
  record[kind.lower()]={'ships':int(ships),'page_total_pt':float(h[1]) if h else None,'logical_page':page[1] if page else None}
  if kind=='BEGIN':
   logic=re.search(r'LOGIC=(\S+)',rest);supp=re.search(r'SUPPLEMENT=(\S+)',rest)
   record.update(logic=logic[1] if logic else None,supplement=supp and supp[1]=='yes')
 for u,run,kind,logical,physical in re.findall(r'\\OLPUnitPage\{([^}]+)\}\{(\d+)\}\{([^}]+)\}\{([^}]+)\}\{(\d+)\}',aux):
  runs.setdefault((u,int(run)),{'unit_id':u,'run':int(run),'pages':[]})['pages'].append({'kind':kind,'logical_page':logical,'physical_page':int(physical)})
 zero=[]
 for (u,run),r in runs.items():
  r['zero_immediate_page_flow']=r.get('begin')==r.get('end')
  r['float_pages']=sorted({x['physical_page'] for x in r['pages'] if x['kind']=='float-end'})
  starts=[x['physical_page'] for x in r['pages'] if x['kind']=='begin'];ends=[x['physical_page'] for x in r['pages'] if x['kind']=='end']
  r['body_page_span']=list(range(min(starts),max(ends)+1)) if starts and ends and min(starts)<=max(ends) else []
  # Boundary writes can land after a page break and are not a claim that every
  # pixel on a boundary page belongs to this unit. Floats have their own record.
  if r['zero_immediate_page_flow']:
   explanation='The body consists of a floating table; its actual float-end page is recorded separately.' if r['float_pages'] else 'Requires explicit content inspection: no immediate page flow or float-end record.'
   if u in {'OLP-0719','OLP-0646'}:explanation='Import driver with no explanatory or exercise body: its chapter heading duplicates an existing chapter, and all imported bodies were rendered earlier. Only that duplicate heading and repeated imports are suppressed.'
   zero.append({'unit_id':u,'run':run,'path':units.get(u,{}).get('path'),'float_pages':r['float_pages'],'explanation':explanation})
 byunit=[]
 for u,meta in units.items():
  rr=[v for (uid,_),v in runs.items() if uid==u]
  rec={'unit_id':u,'path':meta['path'],'runs':rr,'entered':bool(rr),'balanced':all('begin' in x and 'end' in x for x in rr),'contexts':sorted({x.get('logic','unknown') for x in rr}),'physical_boundary_pages':sorted({x['physical_page'] for r in rr for x in r['pages'] if x['kind'] in {'begin','end'}}),'physical_page_spans_and_float_pages':sorted({p for r in rr for p in r['body_page_span']+r['float_pages']})}
  byunit.append(rec)
 summary={'assembled_sha256':manifest['assembled_sha256'],'log_sha256':sha(a.run/(NAME+'.log')),'aux_sha256':sha(a.run/(NAME+'.aux')),'unit_count':len(units),'unique_entered_units':sum(x['entered'] for x in byunit),'total_unit_uses':len(runs),'unentered_units':[x['unit_id'] for x in byunit if not x['entered']],'unbalanced_units':[x['unit_id'] for x in byunit if not x['balanced']],'zero_immediate_page_flow_uses':zero,'all_units_entered_and_balanced':all(x['entered'] and x['balanced'] for x in byunit),'units':byunit}
 (records/'unit-rendering.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n')
 with (records/'unit-pages.tsv').open('w',newline='',encoding='utf-8') as h:
  w=csv.writer(h,delimiter='\t');w.writerow(['unit','path','run','logic','supplement','begin_physical','end_physical','float_physical_pages','zero_immediate_page_flow'])
  for r in sorted(runs.values(),key=lambda x:(x['unit_id'],x['run'])):
   pp=r['pages'];start=[x['physical_page'] for x in pp if x['kind']=='begin'];end=[x['physical_page'] for x in pp if x['kind']=='end']
   w.writerow([r['unit_id'],units.get(r['unit_id'],{}).get('path'),r['run'],r.get('logic'),r.get('supplement'),','.join(map(str,start)),','.join(map(str,end)),','.join(map(str,r['float_pages'])),r['zero_immediate_page_flow']])

 # Runtime observations preserve the original branch choice and its input line.
 choices=[dict(id=int(i),unit=u,line=int(line),tags=tags,branch=branch) for i,u,line,tags,branch in re.findall(r'OLPTAG-CHOICE ID=(\d+) UNIT=(\S+) LINE=(\d+) TAGS=(.*?) BRANCH=(true|false)',s)]
 states=[dict(unit=u,phase=phase,run=int(run),active_tags=active.strip(',').split(',') if active.strip(',') else []) for u,phase,run,active in re.findall(r'OLPTAG-STATE UNIT=(\S+) PHASE=(\S+) RUN=(\d+) ACTIVE=([^\r\n]*)',s)]
 changes=[dict(unit=u,line=int(line),tags=tags,value=value) for u,line,tags,value in re.findall(r'OLPTAG-SET UNIT=(\S+) LINE=(\d+) TAGS=(.*?) VALUE=(true|false)',s)]
 guardreport={'log_sha256':sha(a.run/(NAME+'.log')),'semantics':'OR over each comma-separated tag list, exactly as supplied open-logic-selective.sty. Decisions include helper-macro calls and the unit logic markers, so runtime counts need not equal literal source-guard counts. Line numbers refer to extracted input or a macro call site.','profile_scope':'One default reader profile, with PL/FOL contexts and source-local changes. Unselected conditional alternatives remain in the byte-exact single-file bodies; they have not all been built as independent profiles.','choice_count':len(choices),'true_choices':sum(x['branch']=='true' for x in choices),'false_choices':sum(x['branch']=='false' for x in choices),'state_count':len(states),'mutations':changes,'unit_states':states,'choices':choices}
 (records/'conditional-runtime.json').write_text(json.dumps(guardreport,ensure_ascii=False,indent=2)+'\n')
 chapters=[dict(part=part,chapter=chapter,unit=u,logical_page=logical,physical_page=int(physical)) for part,chapter,u,logical,physical in re.findall(r'\\OLPChapterPage\{([^}]+)\}\{([^}]+)\}\{([^}]+)\}\{([^}]+)\}\{(\d+)\}',aux)]
 import fitz
 pdf=fitz.open(a.run/(NAME+'.pdf'));toc=pdf.get_toc()
 for n,c in enumerate(chapters,1):
  c['number']=n;c['path']=units[c['unit']]['path'];c['title']=next((title for level,title,page in toc if level==2 and page==c['physical_page']),None);c['inspection_status']='pending actual rendered-page inspection'
 chapterreport={'pdf_sha256':sha(a.run/(NAME+'.pdf')),'page_count':len(pdf),'chapter_count':len(chapters),'chapters':chapters,'note':'Physical chapter starts are emitted after the actual source chapter heading. This manifest is an inspection plan, not evidence that the pages were viewed.'}
 (records/'chapter-pages.json').write_text(json.dumps(chapterreport,ensure_ascii=False,indent=2)+'\n')
 with (records/'chapter-pages.tsv').open('w',newline='',encoding='utf-8') as f:
  w=csv.DictWriter(f,fieldnames=['number','part','chapter','unit','path','title','logical_page','physical_page','inspection_status'],delimiter='\t');w.writeheader();w.writerows(chapters)

 print(json.dumps({k:v for k,v in summary.items() if k!='units'},ensure_ascii=False,indent=2))
if __name__=='__main__':main()
