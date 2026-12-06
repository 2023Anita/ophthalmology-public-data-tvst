"""Load the releases as device-specific per-eye time/sensitivity series."""
from pathlib import Path
from zipfile import ZipFile
import re
import xml.etree.ElementTree as ET

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
INPUT = ROOT / 'feasibility'


def grape_followup():
    xml_ns = {'s': 'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}
    with ZipFile(INPUT / 'grape-v1.xlsx') as workbook:
        strings = [''.join(e.itertext()) for e in ET.fromstring(workbook.read('xl/sharedStrings.xml'))]
        sheet = ET.fromstring(workbook.read('xl/worksheets/sheet2.xml'))
        rows = [
            {
                re.sub(r'\d+', '', c.get('r')): strings[int(v.text)] if c.get('t') == 's' else v.text
                for c in row if (v := c.find('s:v', xml_ns)) is not None
            }
            for row in sheet.findall('.//s:row', xml_ns)
        ]
    assert [rows[0][col] for col in 'ABCD'] == [
        'Subject Number', 'Laterality', 'Visit Number', 'Interval Years']
    columns = [col for col in rows[2] if col not in set('ABCDEFGH')]
    assert [int(rows[1][col]) for col in columns] == list(range(61))
    frame = pd.DataFrame(rows[2:])
    VF = frame[columns].astype(float)
    assert VF.columns[VF.eq(-1).all()].tolist() == ['AD', 'AO']
    values = VF.drop(columns=['AD', 'AO'])
    assert values.notna().all().all() and values.ge(-1).all().all()
    return pd.DataFrame({'patient': frame.A.astype(str), 'eye':frame.B, 't':frame.D.astype(float),
                         'ms':values.clip(lower=0).mean(axis=1), 'aux':values.mean(axis=1)})


def uw_followup():
    df = pd.read_csv(INPUT / 'uwhvf-vf.csv', usecols=['PatID','Eye','Time_from_Baseline','MS','MTD'])
    return df.rename(columns={'PatID':'patient','Eye':'eye','Time_from_Baseline':'t','MS':'ms','MTD':'aux'})


def lei_followup(variant):
    df = pd.read_csv(INPUT / f'lei-{variant}.csv')
    points = [col for col in df.columns if re.fullmatch(r'vf\.\d+', col)]
    assert len(points) == 52
    assert df[['person','eye','visit']].duplicated().sum() == 0
    return pd.DataFrame({'patient':df['person'], 'eye':df['eye'], 't':0.5*(df['visit']-1),
                         'ms':df[points].clip(lower=0).mean(axis=1)})


def load_inputs():
    groups = {'UWHVF':uw_followup(), 'GRAPE':grape_followup(),
              'LEI progressing':lei_followup('reliable'), 'LEI stable':lei_followup('stable_reliable')}
    for frame in groups.values():
        assert not frame[['patient','eye','t']].duplicated().any()
        assert np.isfinite(frame[['t','ms']].to_numpy()).all()
        assert (frame['t'] >= 0).all()
    return groups


def inventory():
    result = {}
    for name, frame in load_inputs().items():
        series = 0
        counts = {12:0, 18:0, 24:0, 36:0}
        for _, rows in frame.groupby(['patient','eye'], sort=False):
            x = np.sort(rows.t.to_numpy())
            if len(x) < 6 or x[-1] - x[0] < 2:
                continue
            series += 1
            for months in counts:
                window = months / 12
                eligible = any(x[a] - x[0] >= 1 and x[-1] - x[a] >= window
                               and x[a+2] - x[a] <= window for a in range(3, len(x)-2))
                counts[months] += eligible
        result[name] = {'visits':len(frame),'patients':int(frame.patient.nunique()),
          'eyes':int(frame.groupby(['patient','eye']).ngroups),
          'eyes_with_6_visits_and_2_year_span':series,
          'eyes_with_structural_anchor_by_window_months':counts,
          'mean_sensitivity_range_db':[float(frame.ms.min()),float(frame.ms.max())]}
    return result


if __name__ == '__main__':
    import json
    report = json.dumps(inventory(), indent=2)
    (INPUT / 'device-window-inventory.json').write_text(report+'\n')
    print(report)
