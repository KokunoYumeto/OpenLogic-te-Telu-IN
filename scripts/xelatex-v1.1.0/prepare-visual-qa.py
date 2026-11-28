#!/usr/bin/env python3
"""Prepare/render the required final-page sample; this does not inspect images."""
from pathlib import Path
import argparse,hashlib,json,subprocess,concurrent.futures,datetime,shutil
import fitz
NAME='openlogic-te-Telu-IN-direct-LaTeX-OLP0722'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def main():
 p=argparse.ArgumentParser();p.add_argument('--deliverables',type=Path,required=True);p.add_argument('--output',type=Path,required=True);p.add_argument('--render',action='store_true');p.add_argument('--dpi',type=int,default=120);p.add_argument('--jobs',type=int,default=4);a=p.parse_args()
 out=a.deliverables.resolve();records=out/'records/build';pdf=out/'te'/(NAME+'.pdf');digest=sha(pdf);chapters=json.loads((records/'chapter-pages.json').read_text());units=json.loads((records/'unit-rendering.json').read_text());target=json.loads((records/'final-visual-targets.json').read_text());doc=fitz.open(pdf);toc=doc.get_toc()
 assert chapters['pdf_sha256']==digest,'Chapter manifest and PDF differ'
 reasons={}
 def add(page,reason):
  assert 1<=page<=len(doc),(page,len(doc));reasons.setdefault(page,[]).append(reason)
 for c in chapters['chapters']:add(c['physical_page'],'Chapter '+str(c['number'])+': '+str(c['title'])+' ['+c['unit']+']')
 for page in [1,2,3]:add(page,'Front matter, title/profile/contents')
 about=next((page for level,title,page in toc if level==1),None)
 if about and about>3:add(about-1,'Final contents page and long page-number alignment')
 for x in target['specific_units']:
  unit=next(u for u in units['units'] if u['unit_id']==x['unit'])
  for page in unit['physical_page_spans_and_float_pages']:add(page,x['unit']+': '+x['reason'])
 bib=[page for level,title,page in toc if 'గ్రంథసూచి' in title]
 if bib:
  for page in [bib[-1],min(bib[-1]+1,len(doc)),len(doc)]:add(page,'Bibliography, citation typography and final page')
 plan={'pdf_sha256':digest,'page_count':len(doc),'chapter_count':chapters['chapter_count'],'planned_page_count':len(reasons),'created_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'render_engine':'Poppler pdftoppm','dpi':a.dpi,'output_directory':str(a.output.resolve()),'status':'plan only; actual view results must be recorded separately','pages':[{'physical_page':page,'image':f'page-{page:04d}.png','reasons':rr,'inspection':'pending'} for page,rr in sorted(reasons.items())]}
 a.output.mkdir(parents=True,exist_ok=True)
 if a.render:
  exe=shutil.which('pdftoppm');assert exe,'Poppler pdftoppm unavailable'
  def render(row):
   page=row['physical_page'];prefix=a.output/f'page-{page:04d}'
   subprocess.run([exe,'-f',str(page),'-l',str(page),'-r',str(a.dpi),'-png','-singlefile',str(pdf),str(prefix)],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.PIPE)
   image=prefix.with_suffix('.png');row['image_sha256']=sha(image);row['image_bytes']=image.stat().st_size
  with concurrent.futures.ThreadPoolExecutor(max_workers=a.jobs) as pool:list(pool.map(render,plan['pages']))
  plan['status']='rendered; images still require actual visual inspection'
 (records/'visual-plan.json').write_text(json.dumps(plan,ensure_ascii=False,indent=2)+'\n')
 # The agreed division is an assignment, never an inspection assertion.
 assigned_chapter_pages=set()
 for reviewer,first,last in [('root',1,28),('early',29,56),('middle',57,84)]:
  pages=[]
  for chapter in chapters['chapters']:
   if first<=chapter['number']<=last:
    page=chapter['physical_page'];assigned_chapter_pages.add(page)
    pages.append({'page':page,'chapter':chapter['number'],'focus':'; '.join(reasons[page]),'image':str((a.output/f'page-{page:04d}.png').resolve())})
  assignment={'pdf_sha256':digest,'reviewer':reviewer,'status':'assigned; requires actual full-size image inspection','pages':pages}
  (records/f'visual-assignment-{reviewer}.json').write_text(json.dumps(assignment,ensure_ascii=False,indent=2)+'\n')
 pages=[{'page':row['physical_page'],'focus':'; '.join(row['reasons']),'image':str((a.output/row['image']).resolve())} for row in plan['pages'] if row['physical_page'] not in assigned_chapter_pages]
 assignment={'pdf_sha256':digest,'reviewer':'build','status':'assigned; requires actual full-size image inspection','pages':pages}
 (records/'visual-assignment-build.json').write_text(json.dumps(assignment,ensure_ascii=False,indent=2)+'\n')
 print(json.dumps({k:v for k,v in plan.items() if k!='pages'},ensure_ascii=False,indent=2))
if __name__=='__main__':main()
