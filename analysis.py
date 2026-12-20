"""Reproducible computational companion. See README.md for scope and provenance."""
import json
import csv
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent if '__file__' in globals() else Path.cwd()
data = json.loads((HERE / 'data.json').read_text())
origin = data.pop('_provenance')
plt.rcParams.update({'font.family':'DejaVu Sans','figure.facecolor':'#f8f5ed',
 'axes.facecolor':'#f8f5ed','axes.spines.top':False,'axes.spines.right':False,
 'font.size':10,'axes.labelcolor':'#19372c','text.color':'#19372c'})
GREEN='#28785b'; GOLD='#bd854b'; BLUE='#4e78a7'

def save(fig, header, rows):
    with (HERE / 'results.csv').open('w', newline='') as f:
        writer=csv.writer(f)
        writer.writerow(header)
        writer.writerows(rows)
    fig.tight_layout(rect=(0,0.06,1,1))
    fig.text(.5,.015,origin,ha='center',fontsize=8,color='#526359',wrap=True)
    fig.savefig(HERE / 'chart.png',dpi=175,bbox_inches='tight')
    plt.close(fig)

a,b=data['abba'],data['baba']
assert a+b>0
D=(a-b)/(a+b)
assert -1<=D<=1
fig,ax=plt.subplots(figsize=(7,3.8))
bars=ax.bar(['Pattern ABBA','Pattern BABA'],[a,b],color=[GREEN,GOLD])
ax.bar_label(bars); ax.set(ylabel='Invented pattern count',title=f'Illustrative D statistic = {D:.3f}',ylim=(0,max(a,b)*1.22))
save(fig,['ABBA','BABA','D'],[(a,b,D)])
