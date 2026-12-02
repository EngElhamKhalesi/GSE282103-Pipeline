#!/usr/bin/env python3
"""Exploratory CPM + Mann–Whitney RNA-seq comparison for siSOWAHA vs siNC."""
import argparse
from pathlib import Path
import numpy as np, pandas as pd
from scipy.stats import mannwhitneyu
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image

def main():
 ap=argparse.ArgumentParser(); ap.add_argument('--input',default='data/GSE282103_gene_count_matrix.csv'); ap.add_argument('--outdir',default='outputs'); a=ap.parse_args()
 df=pd.read_csv(a.input); out=Path(a.outdir); out.mkdir(parents=True,exist_ok=True)
 ctl=[c for c in df if c.startswith('siNC_')]; trt=[c for c in df if c.startswith('siSOWAHA_')]
 if len(ctl)<2 or len(trt)<2: raise ValueError('Require >=2 replicates for siNC and siSOWAHA')
 counts=df[ctl+trt].apply(pd.to_numeric,errors='raise'); libs=counts.sum()
 if (counts<0).any().any() or (libs<=0).any(): raise ValueError('Counts must be nonnegative and library totals positive')
 lc=np.log2(counts.div(libs,axis=1)*1e6+.5); rows=[]
 for i,g in enumerate(df.gene_id):
  x=lc.loc[i,ctl].to_numpy(); y=lc.loc[i,trt].to_numpy(); rows.append([g,df.loc[i,'gene_name'] if 'gene_name' in df else g, float(y.mean()-x.mean()),float(mannwhitneyu(y,x,alternative='two-sided',method='asymptotic').pvalue),float(x.mean()),float(y.mean())])
 res=pd.DataFrame(rows,columns=['gene_id','gene_name','log2FC','p_value','mean_log2CPM_siNC','mean_log2CPM_siSOWAHA']); order=np.argsort(res.p_value.values); ranks=np.empty(len(res)); ranks[order]=np.arange(1,len(res)+1); q=res.p_value.values*len(res)/ranks
 # BH adjusted monotonicity
 qsort=np.minimum.accumulate(q[order][::-1])[::-1]; adj=np.empty(len(res)); adj[order]=np.minimum(qsort,1); res['FDR_BH']=adj; res['significant']=(adj<.05)&(res.log2FC.abs()>=1); res.sort_values('p_value').to_csv(out/'GSE282103_differential_expression.csv',index=False)
 fig,ax=plt.subplots(figsize=(8,6)); ax.scatter(res.log2FC,-np.log10(res.p_value.clip(1e-300)),s=12,c=np.where(res.significant,'#c43c39','#9aa3ad')); ax.axvline([-1,1][0],ls='--',c='grey'); ax.axvline(1,ls='--',c='grey'); ax.set(xlabel='Mean log2-CPM difference (siSOWAHA − siNC)',ylabel='−log10(p-value)',title='GSE282103: siSOWAHA vs siNC'); fig.tight_layout(); plot=out/'GSE282103_volcano.png'; fig.savefig(plot,dpi=180); plt.close(fig)
 s=getSampleStyleSheet(); pdf=SimpleDocTemplate(str(out/'GSE282103_statistical_analysis_Elham_Khalesi.pdf'),pagesize=letter); pdf.build([Paragraph('Exploratory Differential Expression',s['Title']),Paragraph('GSE282103 | siSOWAHA versus siNC | Elham Khalesi',s['Heading2']),Paragraph(f'{len(res)} genes; {len(ctl)} and {len(trt)} replicates. {int(res.significant.sum())} genes pass BH FDR < 0.05 and |log2FC| >= 1.',s['BodyText']),Spacer(1,10),Image(str(plot),width=450,height=338),Paragraph('CPM normalization, log2(CPM + 0.5), two-sided Mann–Whitney tests, and Benjamini–Hochberg adjustment. Exploratory only: small replicate count and simple tests do not replace DESeq2/edgeR. Demo counts are synthetic and are not GEO measurements or biological evidence.',s['BodyText'])]); print(f'Analyzed {len(res)} genes; significant={int(res.significant.sum())}')
if __name__=='__main__': main()
