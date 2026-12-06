"""Draw publication-ready plots from aggregate replay outputs only."""
from pathlib import Path
import os

import matplotlib as mpl
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter
import numpy as np
import pandas as pd

ROOT=Path(__file__).resolve().parents[1]
RESULTS=ROOT/'analysis'/'results'
OUT=ROOT/'figures'
OUT.mkdir(exist_ok=True)
mpl.rcParams.update({'font.family':'DejaVu Sans','font.size':8,'axes.spines.right':False,
                      'axes.spines.top':False,'pdf.fonttype':42,'figure.dpi':125})
COLORS=['#35454D','#0072B2','#CE5800']
SCENARIOS=['original','omit_first','omit_second']
LABELS=['Full record','Omit first','Omit second']
STYLES=['-','--','-.']
contrasts=pd.read_csv(RESULTS/'contrasts.csv')
flow=pd.read_csv(RESULTS/'flow.csv')
curves=pd.read_csv(RESULTS/'cumulative_confirmation.csv')
primary=contrasts.query("analysis == 'Primary'").set_index('cohort')
uw=primary.loc['UWHVF']


def export(fig,name):
    target=os.environ.get('OIOI_PLOT_TARGET')
    if target is None or name == target:
        fig.savefig(OUT/(name+'.pdf'))
        fig.savefig(OUT/(name+'.png'),dpi=600)
    plt.close(fig)


fig, ax=plt.subplots(figsize=(7.2,3.75),layout='constrained')
steps=['All eyes','Trend-evaluable','First alert','24-month coverage','Two retests']
columns=['all_eyes','sufficient_baseline','ever_alert','full_window_after_alert','included']
offsets=[-.21,0,.21]
cohorts=[c for c in primary.index if not c.startswith('LEI')]
for cohort, delta, color, marker in zip(cohorts,offsets,['#0072B2','#009E73','#CE5800'],['o','s','^']):
    subset=flow[(flow.cohort==cohort)&(flow.analysis=='Primary')].iloc[0]
    for index,key in enumerate(columns):
        count=int(subset[key])
        y=len(steps)-index-1+delta
        ax.scatter(count,y,s=28,color=color,marker=marker,label=cohort if index==0 else None)
        ax.annotate(f'{count:,}',(count,y),xytext=(6,0),textcoords='offset points',va='center')
ax.set_yticks(np.arange(5),steps[::-1])
ax.set_xscale('symlog',linthresh=1)
ax.set_xlim(-.18,18000)
ax.set_xticks([0,1,10,100,1000,10000],['0','1','10','100','1,000','10,000'])
ax.set_ylim(-.4,4.5)
ax.set_xlabel('Eyes (logarithmic scale for positive counts)')
ax.set_title('Study flow and post-alert eligibility',loc='left',fontweight='bold')
ax.legend(frameon=False,loc='lower right')
export(fig,'fig1-flow')

fig, axes=plt.subplots(1,2,figsize=(7.2,3.35),layout='constrained',sharey=True)
for panel,ax,cohort in zip('AB',axes,['UWHVF','Indiana']):
    sub=curves[curves.cohort.eq(cohort)]
    row=primary.loc[cohort]
    for scenario,label,color,linestyle in zip(SCENARIOS,LABELS,COLORS,STYLES):
        points=sub[sub.scenario.eq(scenario)]
        assert int(points.confirmed.iloc[-1]) == int(row[scenario])
        ax.step(points.month,points.confirmed/points.eyes,where='post',label=label,color=color,ls=linestyle,lw=2)
    ax.set(xlim=(0,24),ylim=(0,1),xticks=[0,6,12,18,24],xlabel='Months since first alert')
    ax.yaxis.set_major_formatter(PercentFormatter(1))
    ax.set_title(f'{panel}   {cohort} · {int(row.eyes)} eyes',loc='left',fontweight='bold')
axes[0].set_ylabel('Cumulative confirmed proportion')
axes[0].legend(loc='upper left',frameon=False)
export(fig,'fig2-confirmation')

fig, ax=plt.subplots(figsize=(7.2,4.25),layout='constrained')
sub=contrasts[contrasts.cohort.eq('UWHVF')].reset_index(drop=True)
for row in sub.itertuples():
    y=len(sub)-row.Index-1
    color=COLORS[1] if row.analysis=='Primary' else COLORS[0]
    if pd.notna(row.ci_low):
        ax.hlines(y,row.ci_low,row.ci_high,color=color,lw=1.4)
    ax.scatter(row.difference_pp,y,s=33,marker='D' if pd.isna(row.ci_low) else 'o',color=color,zorder=3)
ax.set_yticks(np.arange(len(sub)),[f'{r.analysis}  ({r.eyes})' for r in sub.iloc[::-1].itertuples()])
ax.axvline(0,color='#83949B',lw=.9,ls=':')
ax.set(xlim=(-35,36),xlabel='Omit first minus omit second (percentage points)')
ax.set_title('Confirmation difference across definitions and windows',loc='left',fontweight='bold')
ax.text(.01,.985,'Line: 95% patient-cluster interval   |   Diamond: interval withheld',
        transform=ax.transAxes,ha='left',va='top',fontsize=7)
ax.set_ylim(-.6,len(sub)+.05)
export(fig,'fig3-sensitivity')

fig, axes=plt.subplots(1,2,figsize=(7.2,3.35),layout='constrained',gridspec_kw={'width_ratios':[1.14,1]})
ax=axes[0]
for y, omitted, color in [(1,1,COLORS[1]),(0,2,COLORS[2])]:
    ax.hlines(y,0,3,color='#B9C3C5',lw=1)
    for t in range(4):
        ax.scatter(t,y,s=64,marker='x' if t==omitted else 'o',
            color=color if t in (omitted,2 if omitted==1 else 1) else '#65767C',zorder=3)
    t=2 if omitted==1 else 1
    ax.annotate('Earliest\nconfirmation',(t,y),xytext=(0,14),textcoords='offset points',ha='center',fontsize=7)
ax.set(xlim=(-.2,3.2),ylim=(-.42,1.7),xticks=range(4),xticklabels=['Alert','Retest 1','Retest 2','Later'],
       yticks=[0,1],yticklabels=['Omit second','Omit first'])
ax.spines[['left','bottom']].set_visible(False)
ax.tick_params(length=0)
ax.set_title('A   Earliest confirmation opportunity',loc='left',fontweight='bold')
ax=axes[1]
quantities=[uw.exactly_two,uw.first_visit_confirmed]
notes=['Only two retests','Confirmed at first retest']
ax.barh([1,0],quantities,color=['#528A78','#687B90'],height=.4)
for y,n in zip([1,0],quantities):
    ax.text(n+1,y,f'{int(n)} / {int(uw.eyes)}',va='center')
ax.set(xlim=(0,55),yticks=[1,0],yticklabels=notes,xlabel='UWHVF eyes')
ax.set_title('B   Observed retests',loc='left',fontweight='bold')
export(fig,'fig4-opportunity')

fig,axes=plt.subplots(1,2,figsize=(7.2,3.28),layout='constrained',sharey=True)
for panel,ax,name in zip('AB',axes,['LEI progressing','LEI stable']):
    row=primary.loc[name]
    numbers=[int(row[key]) for key in SCENARIOS]
    ax.bar(range(3),np.array(numbers)/row.eyes,color=COLORS,width=.62)
    for i,n in enumerate(numbers):
        ax.text(i,n/row.eyes+.035,f'{n}/{int(row.eyes)}',ha='center',va='bottom')
    ax.set(ylim=(0,1),xticks=range(3),xticklabels=LABELS)
    ax.set_title(f'{panel}   {name} simulator',loc='left',fontweight='bold')
    ax.yaxis.set_major_formatter(PercentFormatter(1))
axes[0].set_ylabel('Confirmed by 24 months')
export(fig,'fig5-simulation')
