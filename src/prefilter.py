#!/usr/bin/env python3
"""Stage-1 deterministic prefilter. A paper goes to the LLM (tier A) if its title/abstract contains any
interpretive/foundational marker; otherwise (tier B) it is labelled NOT_MOOT by rule.
Validated against 1,620 papers that the LLM classified in full (see README)."""
import re, json, sys
MARKERS = re.compile(r"local[- ]realis|realism|realistic|action[- ]at[- ]a[- ]distance|spooky|hidden[- ]variable|faster[- ]than[- ]light|superluminal|EPR (paradox|argument|problem|reasoning)|Einstein[- ,]+Podolsky[- ,]+(and )?Rosen (paradox|argument|problem|reasoning)|Bell'?s theorem|Bell theorem|(in)?completeness|interpretation|Bohm|many[- ]worlds|Everett|ontolog|counterfactual|free will|measurement problem|non-?locally|non-?local (character|nature|feature|influence|effect|action|connection|causation)|(non-?locality|non-?local) of (nature|quantum|the (world|universe)|reality)|(quantum mechanics|quantum theory|nature|world|reality) (is|are) (intrinsically |inherently |genuinely |truly |fundamentally )?non-?local|instantaneous|retrocaus|elements? of reality|philosoph|reality|consciousness|wave[- ]?function collapse|collapse of the wave|reduction of the (state|wave)", re.I)
def flagged(p): return bool(MARKERS.search(p['title'] + ' ' + p['abstract']))
if __name__ == '__main__':
    import glob
    done = set()
    for f in glob.glob('data/batches/all/gemini-4-neon-medium/*.json'):
        done |= {x['arxiv_id'] for x in json.load(open(f))}
    papers = [json.loads(l) for l in open('data/corpus.jsonl')]
    a = [p['arxiv_id'] for p in papers if flagged(p) and p['arxiv_id'] not in done]
    open('data/tierA_ids.txt','w').write('\n'.join(a) + '\n')
    print(len(a))
