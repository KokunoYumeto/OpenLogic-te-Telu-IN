#!/usr/bin/env python3
"""Assemble the 722 manifest units without changing a byte of their document bodies.

Dependencies remain in the supplied source archive. --allow-pending is only for
build development: the final release must omit that option.
"""
from pathlib import Path
import argparse, json, re, hashlib, csv

def sha(x): return hashlib.sha256(x).hexdigest()

def main():
 p=argparse.ArgumentParser();p.add_argument('--source',type=Path,required=True);p.add_argument('--deliverables',type=Path,required=True);p.add_argument('--allow-pending',action='store_true');a=p.parse_args()
 src=a.source.resolve();out=a.deliverables.resolve();te=out/'te';te.mkdir(parents=True,exist_ok=True)
 original=(src/'te/openlogic-te-Telu-IN-direct-LaTeX-OLP0722-v1.0.5.tex').read_text()
 pre=original[:original.index('% BEGIN TRANSLATED UNIT')]
 pre=pre.replace('\\usepackage{fontspec}', '\\usepackage[no-math]{fontspec}')
 # adjustbox uses literal ! internally; load it before OLP makes ! active.
 pre=pre.replace('\\input{upstream/sty/open-logic.sty}', '\\usepackage{adjustbox}\n\\input{upstream/sty/open-logic.sty}')
 fontpreamble=r"""\setmainfont{OLPTeluguSerif-Regular.ttf}[Path=fonts/,Script=Telugu,Language=Telugu,
  BoldFont=OLPTeluguSerif-Bold.ttf,ItalicFont=OLPTeluguSerif-Italic.ttf,
  BoldItalicFont=OLPTeluguSerif-BoldItalic.ttf]
\setsansfont{OLPTeluguSerif-Regular.ttf}[Path=fonts/,Script=Telugu,Language=Telugu,
  BoldFont=OLPTeluguSerif-Bold.ttf,ItalicFont=OLPTeluguSerif-Italic.ttf,
  BoldItalicFont=OLPTeluguSerif-BoldItalic.ttf]
\setmonofont{OLPTeluguSerif-Regular.ttf}[Path=fonts/,Script=Telugu,Language=Telugu,
  BoldFont=OLPTeluguSerif-Bold.ttf,ItalicFont=OLPTeluguSerif-Italic.ttf,
  BoldItalicFont=OLPTeluguSerif-BoldItalic.ttf]
\newcommand{\telugufont}{\rmfamily}
% All text faces contain Telugu and Latin glyphs. No fragile run transitions.
\ExplSyntaxOn
\int_step_inline:nnn {"0C00}{"0C7F}{\char_set_catcode_letter:n {#1}}
\ExplSyntaxOff
"""
 pre=pre[:pre.index('\\setmainfont')]+fontpreamble+pre[pre.index('\\XeTeXgenerateactualtext'):]
 pre=pre.replace('సమగ్ర పాఠక PDFను సెమాంటిక్ HTML నుంచి రూపొందించారు.', 'ఈ సంచికను XeLaTeXతో అక్షరరూపకల్పన చేశారు.')
 pre=pre.replace('% ఈ ఫైలు ఒకే మూలసంగ్రహం; ప్రచురిత PDFను HTML పాఠక రూపం నుంచి నిర్మించారు.', '% సవరించిన 722 విభాగాల మూలసంగ్రహం; XeLaTeX నిర్మాణం.')
 pre=pre.replace('pdftitle={ఓపెన్ లాజిక్ తెలుగు — పూర్తి 722-విభాగాల మూలసంగ్రహం}', 'pdftitle={ఓపెన్ లాజిక్ టెక్స్ట్ — తెలుగు సంచిక}')
 pre=pre.replace('\\input{upstream/sty/open-logic-defer.sty}', '% Problems remain inline: the single-file compendium has no import scopes.')
 pre=pre.replace('\\problemsperchapter', '')
 pre=pre.replace('\\RenewDocumentCommand\\olimport{s o m o}{}', '')
 pre=pre.replace('\\ProvideDocumentCommand\\subfile{m}{}', '')
 pre=pre.replace('\\RenewDocumentCommand\\subfile{m}{}', '')
 pre=pre.replace('\\raggedbottom', '\\raggedbottom\n\\listfiles\n\\errorcontextlines=100\n')
 tokenfile=out/'records/early/reviewed_token_forms.json'
 tokenmap=json.loads(tokenfile.read_text())['tokens']
 tokenlines=['% Six-form token overrides reviewed in this run; do not derive plurals.']
 for term,forms in tokenmap.items():
  assert set(forms)==set('sSpPaA'),term
  for form in 'sSpPaA':tokenlines.append('\\definetoken{'+form+'}{'+term+'}{'+forms[form]+'}')
 tokenoverride='\n'.join(tokenlines)+'\n'
 (te/'scripts/token-overrides.tex').write_text(tokenoverride)
 extra=te/'scripts/build-preamble.tex'
 if extra.exists():pre=pre.replace('\\begin{document}',tokenoverride+'\n'+extra.read_text()+'\n'+(te/'scripts/build-graph.tex').read_text()+'\n\\begin{document}',1)
 pre,prologue=pre.split('\\begin{document}',1)
 prologue=prologue.replace('ఓపెన్ లాజిక్ తెలుగు', 'ఓపెన్ లాజిక్ టెక్స్ట్',1)
 prologue=prologue.replace('పూర్తి 722-విభాగాల సవరించగల LaTeX మూలసంగ్రహం', 'తెలుగు సంచిక',1)
 prologue=prologue.replace('\\vfill', '{\\large సవరించిన సంచిక — 28 నవంబరు 2026\\par}\n\\vfill',1)
 prologue=prologue.replace('ఈ సంచికను XeLaTeXతో అక్షరరూపకల్పన చేశారు.', '')

 profile=(te/'scripts/reader-profile.tex').read_text()
 prologue=prologue.replace('\\frontmatter','\\frontmatter\n'+profile,1)
 rows=list(csv.DictReader((src/'UNITS.tsv').open(),delimiter='\t'))
 old=json.loads((src/'te/direct-LaTeX-ASSEMBLY.json').read_text());roles={x['unit_id']:x['source_role'] for x in old['units']}
 parts=[pre.encode()];offset=len(parts[0]);entries=[];pending=[]
 for r in rows:
  rel=r['path below content/'];unit=r['unit'];f=te/'translation/content'/rel
  if not f.exists():
   if not a.allow_pending:raise RuntimeError('Missing revised unit '+unit)
   f=src/'te/translation/content'/rel
  raw=f.read_bytes();m=re.search(rb'\\begin\s*\{document\}',raw);e=re.search(rb'\\end\s*\{document\}',raw)
  reviewpath=out/'records/units'/(unit+'.json')
  review=json.loads(reviewpath.read_text()) if reviewpath.exists() else {}
  audited=review.get('status')=='revised and checked' and review.get('sentence_comparison_asserted') is True and review.get('sha256')==sha(raw) and f.is_relative_to(te/'translation/content')
  if not audited:
   if not a.allow_pending:raise RuntimeError('Missing, incomplete, or stale review record for '+unit)
   pending.append(unit)
  if m or e:
   assert m and e and m.end()<e.start(),unit
   body=raw[m.end():e.start()];kind='document_body'
  else:body=raw;kind='unwrapped_fragment'
  prefix=f'% BEGIN REVISED UNIT {unit} | content/{rel} | sha256:{sha(raw)}\n\\begin{{filecontents*}}[overwrite]{{olp-units/{rel}}}\n\\OLPUnitBegin{{{unit}}}{{{rel}}}\n'.encode()
  end=f'\\OLPUnitEnd{{{unit}}}\n\\end{{filecontents*}}\n% END REVISED UNIT {unit}\n'.encode()
  block=prefix+body+(b'' if body.endswith(b'\n') else b'\n')+end
  entries.append(dict(unit_id=unit,path='translation/content/'+rel,source_role=roles[unit],extraction=kind,raw_bytes=len(raw),raw_sha256=sha(raw),inlined_body_offset=offset+len(prefix),inlined_body_bytes=len(body),inlined_body_sha256=sha(body),revision_pending=unit in pending))
  parts.append(block);offset+=len(block)
 if pending:prologue=prologue.replace('\\vfill','\\par\\bigskip{\\large నిర్మాణ పరీక్ష కోసం తాత్కాలిక సంచిక. ఇంకా '+str(len(pending))+' విభాగాల సమీక్ష పూర్తి కాలేదు.\\par}\n\\vfill',1)
 parts.append(('\n\\begin{document}'+prologue+'\n\\subfile{olp-units/open-logic-about.tex}\n\\subfile{olp-units/content.tex}\n\\clearpage\n\\OLPSupplementtrue\n').encode())
 for r in rows:
  parts.append(('\n\\ifcsname OLPSeen@'+r['unit']+'\\endcsname\\else\\subfile{olp-units/'+r['path below content/']+'}\\fi\n').encode())
 parts.append(b'\n\\backmatter\n\\bibliographystyle{upstream/bib/natbib-oup}\n\\bibliography{upstream/bib/open-logic}\n\\end{document}\n')
 data=b''.join(parts);name='openlogic-te-Telu-IN-direct-LaTeX-OLP0722.tex'
 for r in entries:assert sha(data[r['inlined_body_offset']:r['inlined_body_offset']+r['inlined_body_bytes']])==r['inlined_body_sha256']
 (te/name).write_bytes(data)
 report=dict(schema='openlogic-te-direct-latex-assembly/2',scope_units=722,source_revision='2e19d0957dca5effe1e739efb13018573bbc41ce',assembled_filename=name,assembled_bytes=len(data),assembled_sha256=sha(data),token_forms_sha256=sha(tokenfile.read_bytes()),pending_revision_units=pending,units=entries,rendering_note='Self-extracting XeLaTeX source: each unit body appears byte for byte once inside filecontents. The Open Logic import graph renders shared PL/FOL units in context; otherwise unvisited supplements are printed afterward. Final assembly requires a completed sentence-comparison review record whose SHA-256 matches each supplied revised unit.')
 (te/'direct-LaTeX-ASSEMBLY.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
 print(json.dumps({'units':len(entries),'pending':len(pending),'bytes':len(data),'sha256':sha(data)}))
if __name__=='__main__':main()
