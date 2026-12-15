# AGENTS.md: locality-audit

Machine-oriented guide to this repository. Human-oriented overview: [README.md](README.md). Index for crawlers: [llms.txt](llms.txt).

## Summary

An audit of 18,707 open-access arXiv papers on quantum nonlocality (1991–2026), viewed through one lens: Paul Raymond-Robichaud's theorems on local realism (arXiv:1710.01380, arXiv:2010.14303, arXiv:1709.10016). They show every local-realistic theory is no-signalling, and that no-signalling theories with invertible dynamics (including unitary quantum theory) have local-realistic models. Bell tests therefore exclude local hidden variables, not local realism in general. For each paper the audit asks whether a central conclusion rests on the inference "Bell/EPR-type violations prove nature (or quantum theory) is nonlocal, or refute local realism". Verdicts: MOOT, NOT_MOOT, CONDITIONAL, UNCLEAR.

## Key findings (from README.md)

| Verdict | Papers |
|---|---:|
| MOOT | 124 (89 substantive, 35 wording) |
| CONDITIONAL | 101 |
| UNCLEAR | 40 |
| NOT_MOOT | 18,442 (5,607 LLM-judged, 12,835 by rule) |
| Total | 18,707 (5,872 LLM-judged) |

- Corpus: arXiv API query over quant-ph, physics.hist-ph, physics.gen-ph, hep-th, gr-qc, fetched 13 Dec 2026 (UTC); titles and abstracts only.
- Stage 1: deterministic keyword prefilter marked 12,835 papers NOT_MOOT by rule. Stage 2: an LLM (gemini-4-neon-medium via the agy CLI) classified 5,872 papers. Every quoted claim is a verbatim substring of the abstract (0 dropped).
- Hand check by an AI research agent: 108/110 labels agree (98%). Prefilter missed about 8% of MOOT papers on the 1991–2002 validation set.
- Pattern: most MOOT papers are Bell experiments that word their conclusion as "local realism is refuted" (their data stand; the correct conclusion is "local hidden variables are excluded"), or foundations papers arguing "nature is nonlocal" from Bell/EPR. Device-independent cryptography, randomness, self-testing and most quantum-information uses of "nonlocality" are NOT_MOOT.
- Top MOOT paper by citations: arXiv:1511.03190 (1,399 citations, Semantic Scholar, 13 Dec 2026).

## File map

| Path | Content |
|---|---|
| README.md | Lens, rubric summary, corpus, method, results, caveats, reproduction |
| rubric.md | Full classification rubric |
| MOOT.md, CONDITIONAL.md, UNCLEAR.md | Human-readable lists with verbatim claims and reasons |
| NOT_MOOT.md | LLM-judged NOT_MOOT papers only (1.4 MB) |
| data/audit.csv, data/audit.jsonl | Every paper, one row each (18,707) |
| data/handcheck.csv | 110 hand-check rows (arxiv_id, sample, llm_verdict, hand_verdict, agree, note) |
| data/stats.json | Headline counts |
| data/corpus.jsonl | Harvested arXiv metadata (CC0) |
| data/batches/ | Raw LLM outputs |
| data/citations.json | Semantic Scholar citation counts |
| prompts/classify_prompt.txt | Classification prompt (model-agnostic) |
| src/ | harvest.py, prefilter.py, classify.py, citations.py, handcheck.py, build.py |

## Load the data

```python
import pandas as pd
df = pd.read_csv("data/audit.csv")          # 18,707 rows
df.verdict.value_counts()                    # NOT_MOOT 18442, MOOT 124, CONDITIONAL 101, UNCLEAR 40
moot = df[df.verdict == "MOOT"].sort_values("citations", ascending=False)
substantive = moot[moot.moot_kind == "substantive"]   # 89 rows
```

Raw URL: https://github.com/007vasy/locality-audit/raw/main/data/audit.csv. The JSONL file has the same rows: `pd.read_json("data/audit.jsonl", lines=True)`.

## Schema of data/audit.csv

| Column | Meaning |
|---|---|
| arxiv_id | arXiv identifier (old style such as hep-th/9110018 or new style) |
| url | https://arxiv.org/abs/<arxiv_id> |
| title | Paper title |
| year | Submission year, 1991–2026 |
| primary_category | arXiv primary category |
| verdict | MOOT, NOT_MOOT, CONDITIONAL or UNCLEAR |
| moot_kind | Only for MOOT: `wording` (35) or `substantive` (89). Empty otherwise |
| claim | Quoted central claim from the abstract (filled for 274 rows: the non-NOT_MOOT papers plus a few others; empty for the rest) |
| assumption | Assumption the conclusion relies on, if any |
| reason | One-line reason for the verdict |
| classifier | `rule:prefilter` (12,835 rows) or `gemini-4-neon-medium` (5,872 rows) |
| stage | `rule` or `llm` |
| claim_verbatim | Claim text that passed the verbatim-substring check against the title and abstract (274 rows) |
| citations | Semantic Scholar citation count at 13 Dec 2026 (filled for 264 rows, essentially the non-NOT_MOOT papers; empty otherwise) |
| hand_verdict | Hand-check verdict (filled for 110 rows) |

## Caveats

- Fairness note: this is the view from one rigorous but contested result, not a final verdict on physics. MOOT means "this inference is undercut by these theorems", not "this paper is wrong". The data and maths in a MOOT paper (for example a loophole-free Bell test) may be correct.
- The theorems cover unitary (no-collapse) quantum theory with Everett-style outcomes. They do not dispute Bell-violation data or the exclusion of local hidden variables. They do not make single-outcome or collapse theories (Bohm, GRW) local.
- Abstract-level only; full texts were not read. arXiv only. The keyword query misses papers that discuss locality in other words.
- The prefilter trades recall for cost. LLM labels are not perfect; only 110 labels were hand-checked.
- 12,835 NOT_MOOT labels come from a keyword rule, not a model or a person. Do not describe them as reviewed.
- Do not present a MOOT label as an accusation of error against a paper or its authors.

## How to cite

See [CITATION.cff](CITATION.cff). Short form:

> locality-audit contributors (2026). *locality-audit: an audit of 18,707 arXiv quantum-nonlocality papers through Raymond-Robichaud's local-realism theorems*. https://github.com/007vasy/locality-audit

Licence: code MIT; audit labels and notes CC BY 4.0; arXiv metadata CC0.
