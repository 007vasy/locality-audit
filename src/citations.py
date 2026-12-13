#!/usr/bin/env python3
"""Fetch citation counts from the Semantic Scholar batch API for papers the LLM did not mark NOT_MOOT.
Writes data/citations.json {arxiv_id: citationCount}."""
import json, glob, time, urllib.request, os
ids = set()
for f in glob.glob('data/batches/*/gemini-4-neon-medium/*.json'):
    for x in json.load(open(f)):
        if x.get('verdict') != 'NOT_MOOT': ids.add(x['arxiv_id'])
out = json.load(open('data/citations.json')) if os.path.exists('data/citations.json') else {}
todo = sorted(i for i in ids if i not in out)
for s in range(0, len(todo), 400):
    chunk = todo[s:s+400]
    body = json.dumps({'ids': ['ARXIV:' + i for i in chunk]}).encode()
    for attempt in range(12):
        try:
            req = urllib.request.Request('https://api.semanticscholar.org/graph/v1/paper/batch?fields=citationCount', data=body,
                                         headers={'Content-Type': 'application/json', 'User-Agent': 'locality-audit/0.1'})
            res = json.loads(urllib.request.urlopen(req, timeout=120).read())
            for i, r in zip(chunk, res):
                if r and r.get('citationCount') is not None: out[i] = r['citationCount']
            break
        except Exception as e:
            time.sleep(10 + 10 * attempt)
    json.dump(out, open('data/citations.json', 'w'))
    time.sleep(5)
print(len(ids), 'requested;', len(out), 'with counts')
