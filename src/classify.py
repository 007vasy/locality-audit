#!/usr/bin/env python3
"""Classify corpus abstracts with Gemini (agy CLI) using prompts/classify_prompt.txt.
Usage: python3 src/classify.py MODEL BATCH_SIZE WORKERS [START END]
Writes data/batches/<model>/batch_NNNNN.json (resumable; existing batches are skipped)."""
import json, os, re, subprocess, sys, concurrent.futures as cf
MODEL, BS, W = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
AGY = os.environ.get('AGY', 'agy')
base = open('prompts/classify_prompt.txt').read()
papers = [json.loads(l) for l in open('data/corpus.jsonl')]
IDS = os.environ.get('IDS')  # optional: restrict to ids listed in this file (one per line)
if IDS:
    keep = [l.strip() for l in open(IDS) if l.strip()]
    byid = {p['arxiv_id']: p for p in papers}
    papers = [byid[k] for k in keep]
TAG = os.environ.get('TAG', 'all')
outdir = f'data/batches/{TAG}/{MODEL}'; os.makedirs(outdir, exist_ok=True)
batches = [papers[i:i+BS] for i in range(0, len(papers), BS)]
S = int(sys.argv[4]) if len(sys.argv) > 4 else 0
E = int(sys.argv[5]) if len(sys.argv) > 5 else len(batches)
def run(i):
    path = f'{outdir}/batch_{i:05d}.json'
    if os.path.exists(path): return i, 'skip'
    b = batches[i]
    body = base + '\n'.join(json.dumps({'arxiv_id':p['arxiv_id'],'title':p['title'],'abstract':p['abstract']}, ensure_ascii=False) for p in b)
    err = ''
    for attempt in range(3):
        r = None
        try:
            r = subprocess.run([AGY,'--model',MODEL,'--disable-slash-commands','--print-timeout','900s','-p='+body], capture_output=True, text=True, timeout=960)
            m = re.search(r'\[.*\]', r.stdout, re.S)
            arr = json.loads(m.group(0))
            ids = {p['arxiv_id'] for p in b}
            got = [x for x in arr if isinstance(x, dict) and x.get('arxiv_id') in ids]
            if len(got) < 0.9*len(b): raise ValueError(f'only {len(got)}/{len(b)}')
            json.dump(got, open(path,'w'))
            return i, f'ok {len(got)}/{len(b)}'
        except Exception as e:
            err = str(e)[:200] + ' | ' + (r.stderr[-300:] if r is not None else '') + ' | ' + (r.stdout[:200] if r is not None else '')
    open(f'{outdir}/batch_{i:05d}.err','w').write(err)
    return i, 'fail ' + err
with cf.ThreadPoolExecutor(W) as ex:
    for i, s in ex.map(run, range(S, min(E, len(batches)))):
        print(i, s, flush=True)
