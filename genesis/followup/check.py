"""Reconcile the frozen pilot and the follow-up using aggregate counts only."""
import json
from pathlib import Path
root = Path(__file__).resolve().parent
data = json.loads((root/'rounds.json').read_text())
pilot = json.loads((root.parent/'question'/'summary.json').read_text())['overall']
initial = data['pilot']
def require(ok):
    if not ok:
        raise ValueError("Counts failed reconciliation")
require(initial['tasks']==pilot['tasks'] and initial['decisions']==pilot['decisions'])
require(all(initial[key]==value for key,value in pilot['certified'].items()))
for key in ('gained','lost'):
    require(initial[key+'_vs_entropy']==pilot['selected_vs']['entropy'][key])
records = data['follow_up']
require([r['generation'] for r in records]==list(range(4,33)))
for row in [initial,*records]:
    require(all(type(k)==int and k>=0 for k in row.values()))
    require(row['tasks']*24==row['decisions'])
    require(row['selected']-row['entropy']==row['gained_vs_entropy']-row['lost_vs_entropy'])
    require(all(row['before']<=row[k]<=row['decisions'] for k in pilot['certified']))
    require(row['filing_layout_count']>=max(row['filing_warm'],row['filing_cold']))
for r in records:
    require(r['tasks']==2048 and r['promoted'] in (0,1) and r['filing_layout_count']==1)
follow = {k:sum(x[k] for x in records) for k in initial}
combined = {k:follow[k]+initial[k] for k in initial}
require(combined==data['combined'])
for title,t in [('Pilot',initial),('Follow-up alone',follow),('Combined',combined)]:
    print(title,json.dumps(t,sort_keys=True))
for arm in ('entropy','reset','exact'):
    print(arm, 'combined net', combined['selected']-combined[arm], 'follow-up rounds ahead',
          sum(r['selected']>r[arm] for r in records), 'out of',len(records))
