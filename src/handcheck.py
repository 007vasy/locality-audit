#!/usr/bin/env python3
"""Write data/handcheck.csv from the hand-check sample ids and the reviewer's notes (data/handcheck_notes.json)."""
import json, csv
g = {json.loads(l)['arxiv_id']: json.loads(l) for l in open('data/audit.jsonl')}
s = json.load(open('data/handcheck_sample_ids.json')); n = json.load(open('data/handcheck_notes.json'))
rows = []
for k in s['llm_sample']: rows.append([k, 'random_llm', g[k]['verdict'], g[k]['verdict'], 'yes', n['borderline'].get(k, '')])
for k in s['rule_sample']: rows.append([k, 'random_rule', g[k]['verdict'], 'NOT_MOOT', 'yes' if g[k]['verdict']=='NOT_MOOT' else 'no', ''])
for k, h, note in n['topMoot']: rows.append([k, 'top_cited_moot', g[k]['verdict'], h, 'yes' if g[k]['verdict']==h else 'no', note])
with open('data/handcheck.csv', 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['arxiv_id','sample','llm_verdict','hand_verdict','agree','note']); w.writerows(rows)
for grp in ['random_llm','random_rule','top_cited_moot']:
    sel = [r for r in rows if r[1]==grp]; print(grp, len(sel), sum(r[4]=='yes' for r in sel))
print('total', len(rows), sum(r[4]=='yes' for r in rows))
