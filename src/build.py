#!/usr/bin/env python3
"""Merge stage-1 rule labels and stage-2 LLM labels into data/audit.jsonl, data/audit.csv, MOOT.md, NOT_MOOT.md,
CONDITIONAL.md, UNCLEAR.md and data/stats.json. Quotes are checked verbatim against the fetched title+abstract."""
import json, glob, csv, collections, re, os, sys
sys.path.insert(0, 'src')
from prefilter import flagged
papers = [json.loads(l) for l in open('data/corpus.jsonl')]
llm = {}
def load(pattern, model):
    for f in sorted(glob.glob(pattern)):
        for x in json.load(open(f)):
            llm.setdefault(x['arxiv_id'], dict(x, classifier=model))
load('data/batches/tierA/gemini-4-neon-medium/*.json', 'gemini-4-neon-medium')
load('data/batches/all/gemini-4-neon-medium/*.json', 'gemini-4-neon-medium')
load('data/batches/tierBcheck/gemini-4-neon-medium/*.json', 'gemini-4-neon-medium')
cites = json.load(open('data/citations.json')) if os.path.exists('data/citations.json') else {}
norm = lambda s: re.sub(r'\s+', ' ', s or '').strip()
rows = []
for p in papers:
    k = p['arxiv_id']; text = norm(p['title'] + ' ' + p['abstract'])
    if k in llm:
        x = llm[k]; v = x.get('verdict', 'UNCLEAR')
        if v not in ('MOOT','NOT_MOOT','CONDITIONAL','UNCLEAR'): v = 'UNCLEAR'
        claim = norm(x.get('claim', ''))
        ok = (claim == '') or (claim in text) or (claim.lower() in text.lower())
        row = dict(verdict=v, claim=claim if ok else '', claim_verbatim=ok if claim else None,
                   assumption=norm(x.get('assumption','')), reason=norm(x.get('reason','')), classifier=x['classifier'],
                   stage='llm')
    elif flagged(p):
        row = dict(verdict='UNCLEAR', claim='', claim_verbatim=None, assumption='', reason='Flagged by stage-1 filter but no LLM label (batch failed).', classifier='none', stage='missing')
    else:
        row = dict(verdict='NOT_MOOT', claim='', claim_verbatim=None, assumption='',
                   reason='Stage-1 rule: no interpretive/foundational marker in title or abstract; nonlocality vocabulary used operationally or in an unrelated sense.',
                   classifier='rule:prefilter', stage='rule')
    rows.append(dict(arxiv_id=k, url=f'https://arxiv.org/abs/{k}', title=p['title'], year=p['year'], primary_category=p['primary_category'],
                     citations=cites.get(k), **row))
hand = {}
if os.path.exists('data/handcheck.csv'):
    for h in csv.DictReader(open('data/handcheck.csv')): hand[h['arxiv_id']] = h['hand_verdict']
WORD = re.compile(r"local[- ]realis", re.I)
SUBST = re.compile(r"non-?local|action at a distance|spooky|superluminal|faster than light|influence|instantaneous", re.I)
for r in rows:
    r['hand_verdict'] = hand.get(r['arxiv_id'])
    if r['verdict'] == 'MOOT':
        t = r['claim'] + ' ' + r['title']
        r['moot_kind'] = 'substantive' if SUBST.search(t) or not WORD.search(t) else 'wording'
    else:
        r['moot_kind'] = None
with open('data/audit.jsonl','w') as f:
    for r in rows: f.write(json.dumps(r, ensure_ascii=False) + '\n')
cols = ['arxiv_id','url','title','year','primary_category','verdict','moot_kind','claim','assumption','reason','classifier','stage','claim_verbatim','citations','hand_verdict']
with open('data/audit.csv','w',newline='') as f:
    w = csv.DictWriter(f, fieldnames=cols); w.writeheader()
    for r in rows: w.writerow({c: r.get(c) for c in cols})
stats = {'corpus': len(rows), 'by_verdict': collections.Counter(r['verdict'] for r in rows),
         'by_stage': collections.Counter(r['stage'] for r in rows),
         'llm_by_verdict': collections.Counter(r['verdict'] for r in rows if r['stage']=='llm'),
         'quotes_dropped_not_verbatim': sum(1 for r in rows if r['claim_verbatim'] is False),
         'moot_kind': collections.Counter(r['moot_kind'] for r in rows if r['verdict']=='MOOT')}
json.dump(stats, open('data/stats.json','w'), indent=1)
def key(r): return (-(r['citations'] or 0), -r['year'])
def md(verdict, fname, title, intro):
    sel = sorted([r for r in rows if r['verdict']==verdict], key=key)
    with open(fname,'w') as f:
        f.write(f'# {title} ({len(sel)} papers)\n\n{intro}\n\nSorted by citation count (Semantic Scholar, where available), then year. Full data: [data/audit.csv](data/audit.csv).\n\n')
        if verdict == 'NOT_MOOT':
            llm_sel = [r for r in sel if r['stage']=='llm']
            f.write(f'{len(llm_sel)} of these were judged by the LLM; the other {len(sel)-len(llm_sel)} were cleared by the stage-1 rule and are listed only in the CSV.\n\n')
            sel = llm_sel
        f.write('| arXiv | Year | Cites | Title | Claim (verbatim from abstract) | Reason |\n|---|---|---|---|---|---|\n')
        for r in sel:
            esc = lambda s: (s or '').replace('|','\\|')
            extra = f' (assumes: {esc(r["assumption"])})' if r['assumption'] else ''
            kind = f' [{r["moot_kind"]}]' if r.get('moot_kind') else ''
            hv = f' (hand-check: {r["hand_verdict"]})' if r.get('hand_verdict') and r['hand_verdict'] != r['verdict'] else ''
            f.write(f'| [{r["arxiv_id"]}]({r["url"]}) | {r["year"]} | {r["citations"] if r["citations"] is not None else ""} | {esc(r["title"])}{kind} | {esc(r["claim"])} | {esc(r["reason"])}{extra}{hv} |\n')
md('MOOT','MOOT.md','MOOT', 'A central conclusion infers from Bell/EPR-type violations that nature or quantum theory is nonlocal, or that local realism in general is refuted. Raymond-Robichaud\'s theorems undercut that inference (see [rubric.md](rubric.md)). The data or mathematics may still be correct.')
md('NOT_MOOT','NOT_MOOT.md','NOT MOOT','Results survive regardless of the locality question (operational/device-independent use of "nonlocality", tests excluding only local hidden variables, or unrelated meanings).')
md('CONDITIONAL','CONDITIONAL.md','CONDITIONAL','The nonlocality conclusion follows from an explicit assumption (single outcomes, collapse, Bohmian ontology, ...) that the theorems do not address. Valid within that assumption.')
md('UNCLEAR','UNCLEAR.md','UNCLEAR','The abstract does not allow a decision.')
print(json.dumps(stats, indent=1))
