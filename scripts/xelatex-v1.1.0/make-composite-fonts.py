#!/usr/bin/env python3
"""Combine Noto Telugu and Noto Roman coverage without changing glyph outlines.

Both inputs are SIL OFL 1.1. Derivative family names deliberately omit reserved
names. The original Telugu GSUB/GPOS script tables survive FontTools' merger.
This solves group-boundary font fallback failures in the single-file XeTeX book.
"""
from pathlib import Path
from fontTools.merge import Merger
import argparse,hashlib,json
p=argparse.ArgumentParser();p.add_argument('--source',type=Path,required=True);p.add_argument('--deliverables',type=Path,required=True);a=p.parse_args()
out=a.deliverables/'te/fonts';out.mkdir(parents=True,exist_ok=True);records=[]
for style in ['Regular','Bold','Italic','BoldItalic']:
 te=a.source/'te/fonts'/('NotoSerifTelugu-Bold.ttf' if style in ['Bold','BoldItalic'] else 'NotoSerifTelugu-Regular.ttf')
 latin=Path('/usr/share/fonts/truetype/noto')/f'NotoSerif-{style}.ttf'
 merger=Merger();font=merger.merge([str(latin),str(te)])
 family='OLP Telugu Serif';sub={'Regular':'Regular','Bold':'Bold','Italic':'Italic','BoldItalic':'Bold Italic'}[style]
 for rec in font['name'].names:
  if rec.nameID==13:rec.string=(a.source/'te/fonts/OFL.txt').read_text().encode(rec.getEncoding(),errors='replace')
  if rec.nameID==0:rec.string='Copyright 2015, 2019-2022 Google LLC. Modified 2026 by the Open Logic Telugu revision run. Licensed under SIL OFL 1.1.'.encode(rec.getEncoding(),errors='replace')
  if rec.nameID in [1,2,3,4,6,16,17]:
   value={1:family,2:sub,3:'OLP-Telugu-Serif-'+style+'-20261128',4:family+' '+sub,6:'OLPTeluguSerif-'+style,16:family,17:sub}[rec.nameID]
   rec.string=value.encode(rec.getEncoding(),errors='replace')
 name='OLPTeluguSerif-'+style+'.ttf';f=out/name;font.save(f)
 coverage=font.getBestCmap()
 records.append({'file':'te/fonts/'+name,'sha256':hashlib.sha256(f.read_bytes()).hexdigest(),'input_files':[{'file':str(x),'sha256':hashlib.sha256(x.read_bytes()).hexdigest()} for x in [latin,te]],'coverage_count':len(coverage),'telugu_coverage_count':sum(0xc00<=c<=0xc7f for c in coverage),'derivation':'FontTools Merger, existing glyph outlines retained; renamed family, merged cmap/GSUB/GPOS.'})
 print(name,len(coverage))
(a.deliverables/'records/build/composite-fonts.json').write_text(json.dumps(records,ensure_ascii=False,indent=2)+'\n')
