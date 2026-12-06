"""Reconstruct the de-identified Indiana standard 24-2 exam series."""
import json
import re
from zipfile import ZipFile
import xml.etree.ElementTree as ET

import numpy as np
import pandas as pd

from inputs import INPUT


def first_worksheet(path):
    ns={'s':'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}
    with ZipFile(path) as work:
        shared=[''.join(n.itertext()) for n in ET.fromstring(work.read('xl/sharedStrings.xml'))]
        sheet=ET.fromstring(work.read('xl/worksheets/sheet1.xml'))
    records=[
        {re.sub(r'\d+','',c.get('r')):shared[int(v.text)] if c.get('t')=='s' else v.text
         for c in r if (v:=c.find('s:v',ns)) is not None}
        for r in sheet.findall('.//s:row',ns)
    ]
    return records[0],pd.DataFrame(records[1:])


def load_indiana():
    subject_headers,subjects=first_worksheet(INPUT/'iu-subjects.xlsx')
    assert subject_headers['C']=='Client Type'
    pwg=subjects[subjects.C.eq('PWG')].B.astype(int)
    assert len(pwg)==77 and not pwg.duplicated().any()

    exam_headers,exams=first_worksheet(INPUT/'iu-fields.xlsx')
    assert [exam_headers[k] for k in 'BDO']==['StudyStartDAYS','Eye','MD']
    location_cols={int(h[1:]):col for col,h in exam_headers.items() if isinstance(h,str) and re.fullmatch(r'L\d+',h)}
    use=[location_cols[i] for i in range(1,55) if i not in (26,36)]
    exams['patient']=pd.to_numeric(exams.C,errors='coerce')
    standard=exams.F.str.startswith(('SS-24-2 Thr','SITA Standard'),na=False)
    exams=exams.loc[exams.patient.isin(pwg) & standard].copy()
    vfs=exams[use].apply(pd.to_numeric,errors='coerce')
    exams['ms']=vfs.clip(lower=0).where(vfs.le(50)).mean(axis=1,skipna=False)
    exams['aux']=pd.to_numeric(exams.O,errors='coerce')
    exams['day']=pd.to_numeric(exams.B,errors='coerce')
    exams['eye']=exams.D
    exams['fp']=pd.to_numeric(exams.M,errors='coerce')
    exams=exams.dropna(subset=['day','ms','eye'])
    keys=['patient','eye','day']
    n_same_day=int(exams.duplicated(keys).sum())
    exams['fp_filtered_ms']=exams['ms'].where(exams['fp'].le(.15))
    exams=exams.groupby(keys,as_index=False).agg(ms=('ms','median'),aux=('aux','median'),
         fp=('fp','max'), fp_filtered_ms=('fp_filtered_ms','median'))
    exams['t']=exams['day']/365.25
    exams['t']-=exams.groupby(['patient','eye'])['t'].transform('min')
    return exams,n_same_day


def structural_support(frame):
    counts={months:0 for months in (12,18,24,36)}
    for key, eye in frame.groupby(['patient','eye']):
        times=np.sort(eye.t.to_numpy())
        for months in counts:
            window=months/12
            counts[months]+=any(times[a]>=1 and times[-1]-times[a]>=window
                    and times[a+2]-times[a]<=window for a in range(3,len(times)-2))
    return dict(visits=len(frame), patients=int(frame.patient.nunique()),
        eyes=int(frame.groupby(['patient','eye']).ngroups), structural_anchors=counts,
        false_positive_nonmissing=int(frame.fp.notna().sum()),
        false_positive_range=[float(frame.fp.min()),float(frame.fp.max())])


if __name__=='__main__':
    frame, duplicate=load_indiana()
    result=dict(**structural_support(frame),additional_same_day_records=duplicate)
    content=json.dumps(result,indent=2)+'\n'
    (INPUT/'indiana-inventory.json').write_text(content)
    print(content)
