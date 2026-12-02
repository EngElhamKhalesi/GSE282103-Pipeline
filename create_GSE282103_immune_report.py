#!/usr/bin/env python3
"""Build a keyword-based immune response report from differential results."""
import argparse,re
from pathlib import Path
import pandas as pd
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import SimpleDocTemplate,Paragraph,Spacer,Image,Table,TableStyle
from reportlab.lib import colors

def main():
 p=argparse.ArgumentParser(); p.add_argument('--input',default='outputs/GSE282103_differential_expression.csv'); p.add_argument('--annotations',default='data/GSE282103_gene_count_matrix.csv'); p.add_argument('--outdir',default='outputs'); a=p.parse_args(); out=Path(a.outdir); out.mkdir(exist_ok=True,parents=True)
 d=pd.read_csv(a.input); ann=pd.read_csv(a.annotations)[['gene_id','Description']]; d=d.merge(ann,on='gene_id',how='left'); hit=d.Description.fillna('').str.contains(r'immune|interferon|cytokine|antigen|T cell|chemokine|inflamm|macrophage|checkpoint',case=False,regex=True); sel=d[hit].sort_values('p_value').head(15)
 if sel.empty: sel=d.nsmallest(15,'p_value')
 fig,ax=plt.subplots(figsize=(8,max(4,.35*len(sel)))); ax.barh(sel.gene_name,sel.log2FC,color=['#bd4b45' if x<0 else '#287a70' for x in sel.log2FC]); ax.axvline(0,c='grey'); ax.set_xlabel('log2FC (siSOWAHA vs siNC)'); ax.set_title('Immune keyword demonstration'); fig.tight_layout(); plot=out/'GSE282103_immune_focus.png'; fig.savefig(plot,dpi=180); plt.close(fig)
 s=getSampleStyleSheet(); rows=[['Gene','log2FC','p-value']]+[[str(x.gene_name),f'{x.log2FC:.3f}',f'{x.p_value:.3g}'] for x in sel.itertuples()]; story=[Paragraph('GSE282103 Immune Response Focus',s['Title']),Paragraph('Prepared for Elham Khalesi',s['Heading2']),Paragraph(f'{len(sel)} keyword-matched demonstration rows selected from {len(d)} genes. Keyword matches are annotations for demonstration only and do not establish immune function or therapeutic relevance.',s['BodyText']),Spacer(1,8),Image(str(plot),width=450,height=min(400,70+len(sel)*14)),Table(rows,repeatRows=1),Spacer(1,10),Paragraph('Exploratory analysis only. Counts bundled here are synthetic demonstration data, not GEO data. Validate with verified measurements and appropriate methods.',s['BodyText'])]; doc=SimpleDocTemplate(str(out/'GSE282103_immune_report_Elham_Khalesi.pdf'),pagesize=letter); doc.build(story); print(f'Immune report created; selected {len(sel)} rows')
if __name__=='__main__': main()
