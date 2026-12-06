"""Observed-series paired replay. Only aggregate outputs are written."""
from functools import lru_cache
import json

import numpy as np
import pandas as pd
from scipy.stats import t as student_t

from inputs import ROOT, load_inputs, lei_followup
from indiana import load_indiana

OUTPUT = ROOT / 'analysis' / 'results'
SCENARIOS = ('original', 'omit_first', 'omit_second')


@lru_cache
def critical_t(n, alpha):
    return student_t.isf(alpha / 2, n - 2)


def meets(x, y, threshold, alpha):
    n = len(x)
    if n < 4 or x[-1] - x[0] < 1:
        return False
    xc = x - x.mean()
    yc = y - y.mean()
    sxx = xc @ xc
    slope = (xc @ yc) / sxx
    if slope > threshold:
        return False
    residual = yc - slope * xc
    se = np.sqrt((residual @ residual) / ((n - 2) * sxx))
    return abs(slope) > critical_t(n, alpha) * se


def confirm(x, y, anchor, last, omit, threshold, alpha, common_after=None):
    history = list(range(anchor + 1))
    consecutive = 1 if common_after is None else 0
    original_first_repeat = False
    for i in range(anchor + 1, last + 1):
        if i == omit:
            continue
        history.append(i)
        if common_after is not None and i <= common_after:
            continue
        hit = meets(x[history], y[history], threshold, alpha)
        if i == anchor + 1:
            original_first_repeat = hit
        consecutive = consecutive + 1 if hit else 0
        if consecutive == 2:
            return x[i] - x[anchor], original_first_repeat
    return np.nan, original_first_repeat


def replay(frame, window=2, threshold=-0.5, alpha=0.05, column='ms', matched=False, common=False, inspect_high=False):
    flow = dict(all_eyes=0, sufficient_baseline=0, ever_alert=0,
                full_window_after_alert=0, two_post_alert_visits=0, included=0)
    quality=dict(high_ms_in_prefix_at_alert=0, high_ms_in_primary_eligible_window=0)
    records = []
    for (patient, _), eye in frame.groupby(['patient','eye'], sort=False):
        flow['all_eyes'] += 1
        eye = eye.sort_values('t').dropna(subset=[column])
        x, y = eye['t'].to_numpy(), eye[column].to_numpy()
        if len(x) < 4 or x[-1] - x[0] < 1:
            continue
        flow['sufficient_baseline'] += 1
        anchor = next((i for i in range(3, len(x)) if meets(x[:i+1], y[:i+1], threshold, alpha)), None)
        if anchor is None:
            continue
        flow['ever_alert'] += 1
        if inspect_high:
            quality['high_ms_in_prefix_at_alert'] += bool((y[:anchor+1]>40).any())
        if x[-1] - x[anchor] < window - 1e-9:
            continue
        flow['full_window_after_alert'] += 1
        last = np.searchsorted(x, x[anchor] + window + 1e-9, side='right') - 1
        if last < anchor + 2:
            continue
        flow['two_post_alert_visits'] += 1
        if matched and x[anchor+2] - x[anchor+1] > 180/365.25:
            continue
        if common and last < anchor + 4:
            continue
        start = anchor + 2 if common else None
        if inspect_high:
            quality['high_ms_in_primary_eligible_window'] += bool((y[:last+1]>40).any())
        timings = [confirm(x, y, anchor, last, omit, threshold, alpha, common_after=start)
                   for omit in (None, anchor+1, anchor+2)]
        records.append(dict(patient=patient, anchor=x[anchor] - x[0], baseline=y[0],
            total_visits=len(x), post_visits=last-anchor, first_gap=x[anchor+1]-x[anchor],
            second_gap=x[anchor+2]-x[anchor+1], repeat_first=timings[0][1],
            **{key:val[0] for key,val in zip(SCENARIOS,timings)}))
    flow['included'] = len(records)
    return pd.DataFrame(records), flow, quality


def summarize(rows, window, seed=20261206):
    n = len(rows)
    empty = dict(eyes=0, patients=0, original=None, omit_first=None, omit_second=None,
                 first_only=0, second_only=0, discordant_patients=0, difference_pp=None,
                 ci_low=None, ci_high=None, mean_unconfirmed_days_difference=None)
    if not n:
        return empty
    observed = rows[list(SCENARIOS)].notna()
    left = observed.omit_first
    right = observed.omit_second
    differ = left.astype(int) - right.astype(int)
    aggregates = pd.DataFrame({'patient':rows.patient,'difference':differ}).groupby('patient').difference.agg(['sum','size'])
    patients = len(aggregates)
    discordant = int(rows.loc[left.ne(right),'patient'].nunique())
    ci = [None,None]
    if discordant >= 5:
        draws = np.random.default_rng(seed).integers(patients, size=(4000,patients))
        diffs = aggregates['sum'].to_numpy()[draws].sum(axis=1) / aggregates['size'].to_numpy()[draws].sum(axis=1)
        if np.ptp(diffs) > 0:
            ci = list(np.quantile(diffs*100,[.025,.975]))
    return dict(eyes=n, patients=patients, **{k:int(observed[k].sum()) for k in SCENARIOS},
        first_only=int((left & ~right).sum()), second_only=int((right & ~left).sum()),
        discordant_patients=discordant, difference_pp=100*float(differ.mean()),
        ci_low=ci[0], ci_high=ci[1], mean_unconfirmed_days_difference=365.25*float(
            (rows.omit_first.fillna(window) - rows.omit_second.fillna(window)).mean()),
        median_first_gap_days=365.25*float(rows.first_gap.median()),
        median_second_gap_days=365.25*float(rows.second_gap.median()),
        exactly_two=int(rows.post_visits.eq(2).sum()), first_visit_confirmed=int(rows.repeat_first.sum()),
        median_baseline_ms=float(rows.baseline.median()),
        median_prior_years=float(rows.anchor.median()),
        median_post_visits=float(rows.post_visits.median()))


def main():
    OUTPUT.mkdir(exist_ok=True)
    summaries = []
    flows = []
    curves = []
    benchmark = []
    uw_quality = {}
    sources=load_inputs()
    sources['Indiana']=load_indiana()[0]
    for name, frame in sources.items():
        variants = [
            ('Primary',{'inspect_high':name=='UWHVF'}), ('12-month window',{'window':1}), ('18-month window',{'window':1.5}),
            ('36-month window',{'window':3}), ('Alpha 0.02',{'alpha':.02}),
            ('Slope -1.0 dB/year',{'threshold':-1}), ('Omissions within 180 days',{'matched':True}),
            ('Common confirmation visits',{'common':True}),
        ]
        if name == 'UWHVF':
            variants += [('Mean total deviation',{'column':'aux'}),
                         ('Exclude UWHVF tests with MS >40 dB',{'column':'screened_ms'})]
            frame=frame.assign(screened_ms=frame.ms.where(frame.ms.le(40)))
            high=frame[frame.ms.gt(40)]
            uw_quality = dict(threshold_db=40, visits_above_threshold=len(high),
                eyes_with_test_above_threshold=high.groupby(['patient','eye']).ngroups,
                maximum_ms_db=float(frame.ms.max()))
        if name == 'GRAPE':
            variants += [('Retain floor code -1',{'column':'aux'}),
                         ('Exclude tests with floor codes',{'column':'without_floor'})]
            frame = frame.assign(without_floor=frame.ms.where(np.isclose(frame.ms,frame.aux)))
        if name == 'Indiana':
            variants += [('Mean deviation',{'column':'aux'}),
                         ('FP ≤15% per exam before same-day median',{'column':'fp_filtered_ms'}),
                         ('Eye-day maximum recorded FP ≤15%',{'column':'reliable_ms'})]
            frame=frame.assign(reliable_ms=frame.ms.where(frame.fp.le(.15)))
        if name.startswith('LEI'):
            variants = variants[:1]
        for variant, args in variants:
            rows, flow, quality = replay(frame, **args)
            if name=='UWHVF' and variant=='Primary':
                uw_quality.update(quality)
            window = args.get('window',2)
            summaries.append(dict(cohort=name, analysis=variant, window_months=12*window, **summarize(rows,window)))
            flows.append(dict(cohort=name, analysis=variant, **flow))
            if variant == 'Primary' and len(rows):
                for month in range(25):
                    for scenario in SCENARIOS:
                        curves.append(dict(cohort=name, month=month, scenario=scenario, eyes=len(rows),
                            confirmed=int(rows[scenario].le(month/12+1e-9).sum())))
        if name.startswith('LEI'):
            benchmark.append(dict(cohort=name, eyes=flow['all_eyes'], ever_alert=flow['ever_alert'],
                design='Independent simulated observation series; stable or progressing generator'))
    true = lei_followup('true')
    simulated_slopes = []
    for _, eye in true.groupby(['patient','eye']):
        x, y = eye['t'].to_numpy(), eye['ms'].to_numpy()
        simulated_slopes.append(float(np.polyfit(x,y,1)[0]))
    indiana=sources['Indiana']
    order_map={
        'Per exam, then aggregate':('fp_filtered_ms','FP ≤15% per exam before same-day median'),
        'Aggregate, then filter':('fp','Eye-day maximum recorded FP ≤15%'),
    }
    fp_rows=[]
    for order,(column,variant) in order_map.items():
        checked=next(row for row in summaries if row['cohort']=='Indiana' and row['analysis']==variant)
        eye_days=(indiana[column].notna() if column=='fp_filtered_ms' else indiana[column].le(.15)).sum()
        fp_rows.append(dict(screening_order=order,retained_eye_days=eye_days, **checked))
    (OUTPUT/'uwhvf-quality.json').write_text(json.dumps(uw_quality,indent=2)+'\n')
    pd.DataFrame(fp_rows).to_csv(OUTPUT/'indiana-fp-order.csv',index=False)
    pd.DataFrame(summaries).to_csv(OUTPUT/'contrasts.csv', index=False)
    pd.DataFrame(flows).to_csv(OUTPUT/'flow.csv', index=False)
    pd.DataFrame(curves).to_csv(OUTPUT/'cumulative_confirmation.csv', index=False)
    (OUTPUT/'simulation.json').write_text(json.dumps(dict(benchmark=benchmark,
        true_global_ms_slope_median=float(np.median(simulated_slopes)),
        true_global_ms_slope_range=list(map(float,[min(simulated_slopes),max(simulated_slopes)]))),
        indent=2)+'\n')
    print(pd.DataFrame(summaries).loc[lambda x:x.analysis.isin(['Primary','Common confirmation visits']),
        ['cohort','analysis','eyes','patients','original','omit_first','omit_second','difference_pp','ci_low','ci_high']].to_string(index=False))
    print(pd.DataFrame(flows).query("analysis == 'Primary'").to_string(index=False))


if __name__ == '__main__':
    main()
