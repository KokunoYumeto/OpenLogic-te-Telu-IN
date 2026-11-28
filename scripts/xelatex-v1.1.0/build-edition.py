#!/usr/bin/env python3
"""Reproduce the XeLaTeX edition using the separately supplied attachment tree.

Usage: python te/scripts/build-edition.py --source /path/to/unpacked/attachments
Use --provisional only during revision; final builds require all 722 overrides.
No original attachment files are copied into the deliverable directory.
"""
from __future__ import annotations
from pathlib import Path
import argparse, subprocess, os, shutil, json, re, hashlib, sys, urllib.request, tarfile, datetime, collections
NAME='openlogic-te-Telu-IN-direct-LaTeX-OLP0722'
PACKAGES={'extarrows':'extarrows.sty','mathdots':'mathdots.sty','isomath':'isomath.sty','fixmath':'fixmath.sty','bussproofs':'bussproofs.sty','prooftrees':'prooftrees.sty','forest-ext':'forest-lib-ext.tagging.sty','thmtools':'thmtools.sty','newtx':'untxsyc.fd','stmaryrd':'stmaryrd.sty','cmbright':'omlcmbr.fd','hfbright':'hfbrmi10.pfb'}

def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def invoke(args,cwd,env,out):
 p=subprocess.run([str(x) for x in args],cwd=cwd,env=env,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
 out.write_bytes(p.stdout)
 print(out.name+': exit '+str(p.returncode),flush=True)
 if p.returncode:raise RuntimeError(p.stdout.decode(errors='replace')[-5000:])
 return p.stdout.decode(errors='replace')
def stats(log):
 s=log.read_text(errors='replace')
 boxes=[float(x) for x in re.findall(r'Overfull \\[hv]box \(([\d.]+)pt',s)]
 refs=re.findall(r"LaTeX Warning: Reference `([^']+)'",s,re.S)
 cites=re.findall(r"Package natbib Warning: Citation `([^']+)'",s,re.S)
 warnings=collections.Counter()
 for line in s.splitlines():
  if 'Warning:' in line:
   line=re.sub(r'Writing or overwriting file.*','Writing or overwriting file [unit]',line)
   warnings[line]+=1
 return dict(errors=len(re.findall(r'^!|(?:LaTeX|Package \S+) Error:',s,re.M)),undefined_references=len(refs),undefined_reference_keys=sorted(set(x.replace('\n','') for x in refs)),undefined_citations=len(cites),undefined_citation_keys=sorted(set(x.replace('\n','') for x in cites)),missing_characters=len(re.findall(r'Missing character:',s)),font_warnings=len(re.findall(r'(?:LaTeX Font|Package (?:fontspec|unicode-math)) Warning:',s)),overfull_boxes=len(boxes),overfull_boxes_over_2pt=sum(x>2 for x in boxes),largest_overfull_box_pt=max(boxes,default=0.0),underfull_boxes=len(re.findall(r'Underfull \\[hv]box',s)),multiply_defined_labels=len(re.findall('multiply defined',s)),rerun_reference_warnings=len(re.findall(r'(?:Label\(s\)|Citation\(s\)) may have changed',s)),hyperref_pdf_string_warnings=len(re.findall(r'Package hyperref Warning: Token not allowed in a PDF string',s)),prooftrees_merged_justification_warnings=len(re.findall(r'Package prooftrees Warning: Merging conflicting justifications',s)),warning_headings=dict(warnings.most_common()))

def main():
 p=argparse.ArgumentParser();p.add_argument('--source',type=Path,required=True);p.add_argument('--deliverables',type=Path,default=Path(__file__).resolve().parents[2]);p.add_argument('--workdir',type=Path);p.add_argument('--provisional',action='store_true');p.add_argument('--skip-font-generation',action='store_true');a=p.parse_args()
 src=a.source.resolve();out=a.deliverables.resolve();work=(a.workdir or out.parent/'build-work-reproduce').resolve();work.mkdir(parents=True,exist_ok=True)
 records=out/'records/build';records.mkdir(parents=True,exist_ok=True);te=out/'te';scripts=te/'scripts';tree=work/'texmf';tree.mkdir(exist_ok=True);run=work/'run';run.mkdir(exist_ok=True)
 env=dict(os.environ);env['max_print_line']='1000';env['TEXMF']='{'+str(tree)+',/usr/share/texmf,/usr/share/texlive/texmf-dist}';env['TEXINPUTS']='.:./upstream//:'+str(tree)+'//:';env['BIBINPUTS']='.:./upstream/bib//:';env['BSTINPUTS']='.:./upstream/bib//:'
 downloads=[]
 for package,file in PACKAGES.items():
  if any(tree.rglob(file)) or subprocess.run(['kpsewhich',file],env=env,capture_output=True).stdout.strip():continue
  url=f'https://mirror.koetsier.org/ctan/systems/texlive/tlnet/archive/{package}.tar.xz'
  archive=work/(package+'.tar.xz');archive.write_bytes(urllib.request.urlopen(url,timeout=60).read())
  with tarfile.open(archive) as tf:
   for member in tf.getmembers():
    if member.name.startswith(('tex/','fonts/')):tf.extract(member,tree,filter='data')
  downloads.append(dict(package=package,url=url,sha256=sha(archive),bytes=archive.stat().st_size))
 if downloads:(records/'reproduction-package-downloads.json').write_text(json.dumps(downloads,indent=2)+'\n')
 # Index read-only distribution trees through local directory symlinks.
 mirrors=[]
 for system,leaf in [('/usr/share/texlive/texmf-dist','texmf-system'),('/usr/share/texmf','texmf-lm')]:
  mirror=work/leaf;mirror.mkdir(exist_ok=True);mirrors.append(mirror)
  for folder in Path(system).iterdir():
   if folder.is_dir() and not (mirror/folder.name).exists():(mirror/folder.name).symlink_to(folder,target_is_directory=True)
 invoke(['mktexlsr',tree,*mirrors],work,env,records/'tex-databases.stdout')
 env['TEXMF']='{'+','.join('!!'+str(x) for x in [tree,*mirrors])+'}'
 env['TEXMFDBS']=env['TEXMF'];env['TEXINPUTS']='.:./upstream//:'
 # Debian images may contain sources but dangling format/database links.
 fmt=tree/'web2c/xelatex.fmt'
 env['TEXFORMATS']=str(tree/'web2c')+'//:'
 if not fmt.exists():
  (tree/'web2c').mkdir(exist_ok=True);config=tree/'tex/generic/config';config.mkdir(parents=True,exist_ok=True);(config/'language.dat').write_text('english hyphen.tex\n')
  invoke(['xetex','-ini','-etex','-jobname=xelatex','-output-directory='+str(tree/'web2c'),'-interaction=nonstopmode','xelatex.ini'],work,env,records/'format-generation.stdout')
 if not a.skip_font_generation:invoke([sys.executable,scripts/'make-composite-fonts.py','--source',src,'--deliverables',out],work,env,records/'font-generation.stdout')
 preflight=[sys.executable,scripts/'preflight.py','--source',src,'--deliverables',out]
 if a.provisional:preflight.append('--provisional')
 invoke(preflight,work,env,records/'preflight.stdout')
 asm=[sys.executable,scripts/'assemble-revised.py','--source',src,'--deliverables',out]
 if a.provisional:asm.append('--allow-pending')
 invoke(asm,work,env,records/'assembly.stdout')
 for name,target in [('upstream',src/'te/upstream'),('fonts',te/'fonts'),(NAME+'.tex',te/(NAME+'.tex'))]:
  link=run/name
  if link.is_symlink():link.unlink()
  elif link.exists():raise RuntimeError('Refusing to replace non-symlink '+str(link))
  link.symlink_to(target,target_is_directory=target.is_dir())
 for unit in json.loads((te/'direct-LaTeX-ASSEMBLY.json').read_text())['units']:
  (run/'olp-units'/unit['path'].removeprefix('translation/content/')).parent.mkdir(parents=True,exist_ok=True)
 cmd=['xelatex','-halt-on-error','-interaction=nonstopmode','-file-line-error',NAME+'.tex']
 invoke(cmd,run,env,records/'xelatex-pass-1.stdout')
 invoke(['bibtex',NAME],run,env,records/'bibtex.stdout')
 invoke(cmd,run,env,records/'xelatex-pass-2.stdout')
 invoke(cmd,run,env,records/'xelatex-pass-3.stdout')
 invoke([sys.executable,scripts/'collect-build-metrics.py','--run',run,'--deliverables',out],work,env,records/'unit-metrics.stdout')
 for ext in ['pdf','log']:shutil.copy2(run/(NAME+'.'+ext),te/(NAME+'.'+ext))
 result=stats(run/(NAME+'.log'));manifest=json.loads((te/'direct-LaTeX-ASSEMBLY.json').read_text());result.update(dict(date_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),engine=subprocess.check_output(['xelatex','--version'],text=True).splitlines()[0],passes=3,bibtex_runs=1,assembled_sha256=sha(te/(NAME+'.tex')),pdf_sha256=sha(te/(NAME+'.pdf')),log_sha256=sha(te/(NAME+'.log')),pending_revision_units=len(manifest['pending_revision_units']),provisional=a.provisional))
 render=json.loads((records/'unit-rendering.json').read_text());result['unique_rendered_units']=render['unique_entered_units'];result['total_unit_uses']=render['total_unit_uses']
 chapters=json.loads((records/'chapter-pages.json').read_text());result['physical_pages']=chapters['page_count'];result['chapter_count']=chapters['chapter_count']
 result['bibtex_metadata_warnings']=len(re.findall(r'^Warning--',(records/'bibtex.stdout').read_text(),re.M))
 result['release_build_gate_passed']=not a.provisional and not manifest['pending_revision_units'] and render['all_units_entered_and_balanced'] and result['chapter_count']==84 and all(result[k]==0 for k in ['errors','undefined_references','undefined_citations','missing_characters','font_warnings','overfull_boxes_over_2pt','multiply_defined_labels','rerun_reference_warnings'])
 (records/'build-validation.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n');print(json.dumps(result,ensure_ascii=False,indent=2))
 if not a.provisional and not result['release_build_gate_passed']:raise SystemExit('Build release gate failed; inspect build-validation.json.')
if __name__=='__main__':main()
