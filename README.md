# locality-audit

An audit of open-access arXiv papers on quantum nonlocality through one lens: **Paul Raymond-Robichaud's theorems on local realism**. For each paper it asks whether a central conclusion rests on the inference "Bell / EPR-type violations prove that nature (or quantum theory) is nonlocal, or that local realism is refuted", which those theorems undercut. Each paper is marked **MOOT**, **NOT_MOOT**, **CONDITIONAL** or **UNCLEAR**.

> Fairness note: this is the view from one rigorous but contested result, not a final verdict on physics. "MOOT" means *this inference is undercut by these theorems*, not *this paper is wrong*. The data and maths in a MOOT paper (for example a loophole-free Bell test) may be correct.

## For AI agents / quick facts

- **What:** audit of 18,707 arXiv quantum-nonlocality papers (1991–2026) through Raymond-Robichaud's local-realism theorems. **124 MOOT** (89 substantive, 35 wording), 101 CONDITIONAL, 40 UNCLEAR, 18,442 NOT_MOOT. Hand-check agreement 108/110 (98%).
- **Data:** [data/audit.csv](data/audit.csv) (one row per paper; columns and loading code in [AGENTS.md](AGENTS.md)) and [data/audit.jsonl](data/audit.jsonl).
- **Agent files:** [AGENTS.md](AGENTS.md) (schema, file map, caveats) · [llms.txt](llms.txt) (index) · [CITATION.cff](CITATION.cff) (how to cite) · web copy: https://007vasy.github.io/locality-audit/
- **Caveat:** abstract-level labels from one contested lens. MOOT means "this inference is undercut", not "this paper is wrong".

## The lens: what Raymond-Robichaud proved

Sources fetched and read for this audit:

| Paper | Link |
|---|---|
| P. Raymond-Robichaud, *The equivalence of local-realistic and no-signalling theories* (first version with G. Brassard) | [arXiv:1710.01380](https://arxiv.org/abs/1710.01380) |
| P. Raymond-Robichaud, *A local-realistic model for quantum theory*, Proc. R. Soc. A 477 (2021) | [arXiv:2010.14303](https://arxiv.org/abs/2010.14303) |
| G. Brassard & P. Raymond-Robichaud, *Parallel Lives: A Local-Realistic Interpretation of "Nonlocal" Boxes*, Entropy 21, 87 (2019) | [arXiv:1709.10016](https://arxiv.org/abs/1709.10016) |
| Conjecture Institute thread, 14 Nov 2026: Bell tests "rule out only one class of local-realistic theories, and quantum theory itself is local realistic" | [x.com/ConjectureInst](https://x.com/ConjectureInst/status/2121659975970046432) |

Statements quoted from the sources:

1. **Every local-realistic theory is no-signalling, and the converse holds for invertible dynamics.** arXiv:1710.01380, abstract: *"We show that every local-realistic theory is a no-signalling theory. We also show that every no-signalling theory with invertible dynamics has a local-realistic model. This applies in particular to unitary quantum theory."* Its Section 6 gives the exact conditions: *"any no-signalling theory that satisfies the postulates of separation, invertible dynamics and phenomenal faithfulness has a local-realistic model."*
2. **Equivalence.** arXiv:2010.14303, introduction: *"given reversible dynamics, a theory is no-signalling if and only if it has a local-realistic model."* The same paper builds an explicit local-realistic model of finite-dimensional unitary quantum theory. It also shows that *"the universal wave function cannot be a complete description of a local reality."*
3. **What Bell's theorem actually rules out.** arXiv:1709.10016: *"the correct implication of Bell's theorem is that quantum theory cannot be described by local hidden variables, not that it is not local-realistic."*

**Assumptions and scope.**
- The model covers *unitary* (no-collapse) quantum theory. Measurements are unitary interactions, and every outcome happens in some "parallel life" (Everett-style). Outcomes at distant sites are related only when their records meet.
- Local realism is defined by nine explicit principles (2010.14303, Sec. 1). It is broader than Bell's "local causality", which is the same thing as local hidden variables with single outcomes.
- The theorems do **not** dispute Bell-violation data. They do **not** dispute that local hidden variables are excluded. They do **not** make single-outcome or collapse theories (Bohm, GRW, real collapse) local.

## Rubric (full text in [rubric.md](rubric.md))

- **MOOT**: a central conclusion infers, from a Bell, CHSH, GHZ or steering violation or from the EPR argument, that nature or quantum theory is nonlocal, involves action at a distance, or refutes local realism *in general*. The claim is not restricted to local hidden variables or to a single-outcome framework.
  - MOOT rows carry a sub-tag. **wording** means the paper says "local realism" in Bell's hidden-variable sense; typical examples are experiments whose data only exclude local hidden variables. **substantive** means the paper claims a nonlocal nature, nonlocal influences or action at a distance.
- **NOT_MOOT**: the results survive regardless of the locality question. This covers operational or device-independent use of "Bell nonlocality" (DI-QKD, randomness, self-testing, nonlocal games), conclusions limited to local hidden variables, papers already arguing that quantum theory is local, and unrelated meanings of "nonlocal" (field theory, gates, operators).
- **CONDITIONAL**: nonlocality follows from an explicit assumption the theorems don't make, such as single outcomes, collapse, Bohmian mechanics or a hidden-variable framework.
- **UNCLEAR**: the abstract doesn't settle it.

## Corpus

The corpus is every arXiv paper (all arXiv papers are open access) that matches the query below. It was fetched with the public arXiv API on 13 Dec 2026 (UTC), one submission year at a time.

```
(cat:quant-ph OR cat:physics.hist-ph OR cat:physics.gen-ph OR cat:hep-th OR cat:gr-qc) AND
(abs:nonlocality OR abs:nonlocal OR abs:"non-locality" OR abs:"non-local" OR abs:"Bell inequality" OR
 abs:"Bell inequalities" OR abs:"Bell test" OR abs:"Bell's theorem" OR abs:"Bell theorem" OR abs:EPR OR
 abs:"Einstein-Podolsky-Rosen" OR abs:steering OR abs:"action at a distance" OR abs:"local realism" OR
 abs:"local hidden variable" OR abs:CHSH OR abs:GHZ)
```

That gives **18,707 papers** (1991–2026). In total, quant-ph has about 193,000 papers. Auditing all of them is neither feasible nor useful, because almost none of them make a locality claim. The query searches titles and abstracts. Full texts were not checked.

## Method

1. **Harvest** ([src/harvest.py](src/harvest.py)) collects the metadata into data/corpus.jsonl.
2. **Stage 1: deterministic prefilter** ([src/prefilter.py](src/prefilter.py)). Papers whose title and abstract contain no interpretive or foundational marker (realism, hidden variable, action at a distance, superluminal, Bell's theorem, EPR paradox, interpretation, Bohm, Everett, ontology, counterfactual, "nature is nonlocal", and similar) are marked **NOT_MOOT by rule**. This covers 12,835 papers.
3. **Stage 2: LLM classification.** Gemini (gemini-4-neon-medium, through the agy CLI) read the full title and abstract of **5,872 papers**:
   - all 4,132 papers flagged by stage 1;
   - all 1,620 papers from 1991–2002, which were classified in full before the prefilter was introduced and serve as its validation set;
   - 120 randomly chosen stage-1 papers, to check how often the rule misses something.

   The model saw 60 papers per call with the prompt in [prompts/classify_prompt.txt](prompts/classify_prompt.txt). It returned JSON with the verdict, a verbatim claim, the assumption and a reason ([src/classify.py](src/classify.py)). Raw outputs are in data/batches/.
4. **Quote check** ([src/build.py](src/build.py)). Every "claim" must be a verbatim substring of the fetched title and abstract. All 5,872 passed; none were dropped.
5. **Citations** come from the Semantic Scholar batch API, for every paper not marked NOT_MOOT ([src/citations.py](src/citations.py)).
6. **Hand check.** The auditor (an AI research agent, not Gemini) read each abstract and checked 110 labels ([data/handcheck.csv](data/handcheck.csv)):
   - 50 random LLM-labelled papers;
   - 40 random rule-labelled papers;
   - the 20 most-cited MOOT papers.

## Results

| Verdict | Papers | of which LLM-judged |
|---|---:|---:|
| MOOT | 124 (89 substantive, 35 wording) | 124 |
| CONDITIONAL | 101 | 101 |
| UNCLEAR | 40 | 40 |
| NOT_MOOT | 18,442 | 5,607 (12,835 by rule) |
| **Total** | **18,707** | 5,872 |

Lists: [MOOT.md](MOOT.md) · [CONDITIONAL.md](CONDITIONAL.md) · [UNCLEAR.md](UNCLEAR.md) · [NOT_MOOT.md](NOT_MOOT.md) (LLM-judged only; the rule-cleared papers are in the CSV) · all rows: [data/audit.csv](data/audit.csv), [data/audit.jsonl](data/audit.jsonl).

**Agreement checks**

| Check | Result |
|---|---|
| Hand check, random LLM labels | 50 / 50 agree (3 borderline, noted) |
| Hand check, random rule labels | 40 / 40 agree |
| Hand check, top-20-cited MOOT | 18 / 20 agree. arXiv:1508.05949 says "rules out *large classes of* local realist theories", which is consistent with the lens, so NOT_MOOT. arXiv:quant-ph/0007008 presupposes a preferred-frame influence, so CONDITIONAL. |
| **Overall hand-check agreement** | **108 / 110 (98%)** |
| LLM on 120 random rule-cleared papers | 119 NOT_MOOT, 1 CONDITIONAL, 0 MOOT |
| Prefilter recall on the 1991–2002 validation set | 55 / 63 non-NOT_MOOT papers flagged; it missed 2 of about 24 MOOT |
| Gemini medium vs low effort (180 papers) | 177 / 180 agree |
| Gemini vs another model family (38 papers) | 34 / 38 agree; all 4 disagreements are NOT_MOOT vs CONDITIONAL/UNCLEAR |

**Pattern.** Most MOOT papers come from two groups:
- Bell experiments that state their conclusion as "local realism is refuted" (the *wording* cases). These include the 2015 loophole-free tests, the cosmic Bell tests and the BIG Bell Test. Their data stand, and under the lens their correct conclusion is "local hidden variables are excluded".
- Foundations papers that argue "nature is nonlocal" from Bell or EPR (the *substantive* cases).

Device-independent cryptography, randomness, self-testing and almost all quantum-information work using "nonlocality" are NOT_MOOT.

## Caveats and limits

- **One lens.** Many physicists, following Bell, use "nonlocal" to mean "violates Bell local causality", and some dispute that Everett-style models are realistic or that probabilities in them make sense. Read MOOT as "undercut under Raymond-Robichaud's definitions".
- **Abstract-level only.** Verdicts are about the claim as stated in the title and abstract. A full text may qualify it.
- **The prefilter trades recall for cost.** On the 1991–2002 validation set it missed about 8% of MOOT papers. Some MOOT papers phrased without the marker words are therefore labelled NOT_MOOT by rule.
- **LLM labels are not perfect.** Hand-check agreement was 98%, but only 110 labels were checked.
- **Coverage.** Only arXiv. The keyword query misses papers that discuss locality in other words (for example, 1710.01380 itself, which says "local-realistic" and "no-signalling"). Publisher-only open-access papers are not included.
- **Citations.** Semantic Scholar counts as of 13 Dec 2026. They are missing for a few papers.

## Reproduce

```bash
python3 src/harvest.py data/corpus.jsonl            # ~4 min, arXiv API, 3.5 s between calls
python3 src/prefilter.py                            # writes data/tierA_ids.txt
IDS=data/tierA_ids.txt TAG=tierA python3 src/classify.py gemini-4-neon-medium 60 6   # needs the agy CLI
python3 src/citations.py && python3 src/handcheck.py && python3 src/build.py
```

classify.py wraps the agy CLI. Any LLM can be used instead by replacing the subprocess call. The prompt is model-agnostic.

## License

Code: MIT. Audit labels and notes: CC BY 4.0. arXiv metadata in data/corpus.jsonl is CC0 (arXiv's metadata licence). Paper texts are not redistributed.
