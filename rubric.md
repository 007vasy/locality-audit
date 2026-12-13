# Rubric: is a paper's central conclusion "moot" under Raymond-Robichaud's locality results?

## The lens (what the theorems say)

Paul Raymond-Robichaud, *The equivalence of local-realistic and no-signalling theories* (arXiv:1710.01380; first version with Gilles Brassard), abstract:

> "We show that every local-realistic theory is a no-signalling theory. We also show that every no-signalling theory with invertible dynamics has a local-realistic model. This applies in particular to unitary quantum theory."

Its conclusion (Sec. 6) restates the precise condition:

> "any no-signalling theory that satisfies the postulates of separation, invertible dynamics and phenomenal faithfulness has a local-realistic model."

Paul Raymond-Robichaud, *A local-realistic model for quantum theory* (arXiv:2010.14303), abstract:

> "We provide a rigorous definition of local realism. We show that the universal wave function cannot be a complete description of a local reality. Finally, we construct a local-realistic model for quantum theory."

and in its introduction:

> "given reversible dynamics, a theory is no-signalling if and only if it has a local-realistic model."

Gilles Brassard & Paul Raymond-Robichaud, *Parallel Lives: A Local-Realistic Interpretation of "Nonlocal" Boxes* (Entropy 21, 87 (2019); arXiv:1709.10016):

> "the correct implication of Bell's theorem is that quantum theory cannot be described by local hidden variables, not that it is not local-realistic"

**Assumptions to keep in view.** The model covers *unitary* (no-collapse, Everett-style "parallel lives") quantum theory, finite-dimensional in 2010.14303 (extended to continuous dimension in C. A. Bedard's thesis). Measurements are themselves unitary interactions; every outcome occurs in some branch; outcomes are related across distant sites only when the records meet. Local realism here means the nine principles of 2010.14303 Sec. 1 (a real world made of systems whose states determine their subsystems' states and evolve under local influence only). It is **not** the same as Bell's "local causality" / local hidden variables with single definite outcomes. The theorems do **not** say Bell-inequality violations are fake, that loophole-free experiments are wrong, or that collapse/single-outcome theories (Bohm, GRW, Copenhagen with real collapse) are local; within those single-outcome frameworks Bell's theorem still forces nonlocality.

## Verdicts

**MOOT** - a central conclusion of the paper (title or abstract) rests on the inference "violation of a Bell/CHSH/GHZ/steering inequality (or the EPR argument) proves that nature / quantum theory is nonlocal, involves action at a distance, or refutes local realism *in general*", without restricting the claim to local hidden variables or to a single-outcome framework. Raymond-Robichaud's results show that the inference does not go through as stated: Bell violations rule out local hidden variables (Bell local causality), not local realism. The *data or maths* may be fine; it is the stated ontological conclusion that is undercut.

**NOT_MOOT** - the results survive regardless of the locality question. Typical cases:
- "Bell nonlocality" / "quantum nonlocality" used as the standard *name* for correlations that violate a Bell inequality (a resource), with operational or information-theoretic results: device-independent QKD, randomness certification, self-testing, nonlocal games, communication complexity, resource theories, detection-efficiency bounds, entanglement witnesses, steering criteria, quantum networks.
- Experimental Bell tests (loophole-free or not) whose claim is "local hidden variable / local causal models are excluded" - the data stand and that conclusion is exactly what Raymond-Robichaud accepts.
- Papers that already argue quantum theory is local (Everett, Deutsch-Hayden, constructor theory, local-realistic models) or that Bell violations only exclude local hidden variables.
- Uses of "nonlocal" with an unrelated meaning (nonlocal field theories, nonlocal operators/potentials, nonlocal gates, nonlocal transport, nonlocal Hamiltonians, nonlocal measurements in the Aharonov sense) or "steering" in an unrelated sense.

**CONDITIONAL** - the conclusion of nonlocality follows from an *explicit* extra assumption that Raymond-Robichaud's model does not make: single definite outcomes, wave-function collapse, a pilot-wave/Bohmian ontology, an objective-collapse model, or a hidden-variable framework. The paper stays valid within that assumption; name the assumption.

**UNCLEAR** - the abstract does not let a careful reader decide (e.g. nonlocality is mentioned but the central claim cannot be pinned down).

## Fairness note

This is an audit through one lens: a rigorous but contested result (many physicists, following Bell, use "nonlocal" to mean "violates Bell local causality", and dispute whether Everett-style models count as realistic). MOOT means "this particular inference is undercut by these theorems", not "the paper is wrong" and not a final verdict on physics.
