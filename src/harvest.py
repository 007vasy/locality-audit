#!/usr/bin/env python3
"""Harvest arXiv metadata for the locality-audit corpus via the public arXiv API (export.arxiv.org).
Respects the 3 s rate limit. Output: data/corpus.jsonl (one paper per line)."""
import json, time, sys, urllib.parse, urllib.request, xml.etree.ElementTree as ET
QUERY = "(cat:quant-ph OR cat:physics.hist-ph OR cat:physics.gen-ph OR cat:hep-th OR cat:gr-qc) AND (abs:nonlocality OR abs:nonlocal OR abs:\"non-locality\" OR abs:\"non-local\" OR abs:\"Bell inequality\" OR abs:\"Bell inequalities\" OR abs:\"Bell test\" OR abs:\"Bell's theorem\" OR abs:\"Bell theorem\" OR abs:EPR OR abs:\"Einstein-Podolsky-Rosen\" OR abs:steering OR abs:\"action at a distance\" OR abs:\"local realism\" OR abs:\"local hidden variable\" OR abs:CHSH OR abs:GHZ)"
NS = {'a':'http://www.w3.org/2005/Atom','arxiv':'http://arxiv.org/schemas/atom','os':'http://a9.com/-/spec/opensearch/1.1/'}
PAGE = 500
def fetch(start, Q):
    url = 'https://export.arxiv.org/api/query?' + urllib.parse.urlencode({'search_query':Q,'start':start,'max_results':PAGE,'sortBy':'submittedDate','sortOrder':'ascending'})
    for attempt in range(6):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent':'locality-audit/0.1'}), timeout=120) as r:
                root = ET.fromstring(r.read())
            entries = root.findall('a:entry', NS)
            total = int(root.find('os:totalResults', NS).text)
            if entries or start >= total: return total, entries
        except Exception as e:
            print('retry', start, e, file=sys.stderr)
        time.sleep(5 + 5*attempt)
    return None, []
out = open(sys.argv[1] if len(sys.argv)>1 else 'data/corpus.jsonl','w')
seen=set(); grand=0
# The API refuses offsets >= 10000, so harvest one submission year at a time.
for year in range(1989, 2027):
    Q = f'({QUERY}) AND submittedDate:[{year}01010000 TO {year}12312359]'
    start=0; total=None
    while True:
        t, entries = fetch(start, Q)
        if t is not None: total = t
        if not entries: break
        for e in entries:
            aid = e.find('a:id',NS).text.rsplit('/abs/',1)[1]
            base = aid.rsplit('v',1)[0] if 'v' in aid.split('/')[-1] else aid
            if base in seen: continue
            seen.add(base)
            rec = {'arxiv_id':base,'version':aid,'title':' '.join(e.find('a:title',NS).text.split()),
                   'abstract':' '.join(e.find('a:summary',NS).text.split()),
                   'published':e.find('a:published',NS).text[:10],
                   'year':int(e.find('a:published',NS).text[:4]),
                   'authors':[a.find('a:name',NS).text for a in e.findall('a:author',NS)],
                   'primary_category':e.find('arxiv:primary_category',NS).get('term'),
                   'categories':[c.get('term') for c in e.findall('a:category',NS)],
                   'journal_ref':(e.find('arxiv:journal_ref',NS).text if e.find('arxiv:journal_ref',NS) is not None else None),
                   'doi':(e.find('arxiv:doi',NS).text if e.find('arxiv:doi',NS) is not None else None)}
            out.write(json.dumps(rec)+'\n')
        out.flush()
        print(year,'start',start,'got',len(entries),'total',total,'unique',len(seen), file=sys.stderr)
        start += PAGE
        time.sleep(3.5)
        if total is not None and start >= total: break
    if total: grand += total
total = grand
print(json.dumps({'query':QUERY,'total_reported':total,'unique':len(seen)}))
