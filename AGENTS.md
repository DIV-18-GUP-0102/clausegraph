# Working on ClauseGraph

ClauseGraph is a solo project. Its goal is to turn static
agreements into executable knowledge, starting with service level agreements.
The product should support public exploration and human review. It does not
provide legal advice. Treat the following as design guidance for future work.

## Architecture

- Keep probabilistic extraction separate from deterministic execution.
  Extracted knowledge is a candidate until a human reviews and approves it.
  Schema validation alone cannot establish correctness.
- Preserve original document structure, terminology and source references.
  Multiple fragments may support one statement and vice versa.
- Distinguish descriptive facts, observed events, normative statements and
  derived conclusions. A violation does not invalidate the obligation.
- Keep the semantic model broad enough to preserve non-executable knowledge.
  Distinguish missing, ambiguous and unsupported inputs from false conditions.
  Never invent facts or numerical thresholds for subjective language.
- Use verified canonical knowledge as the authority. Derive graph views from
  it and trace evaluation steps back to evidence and scenario inputs.
- Bound and test the executable grammar. ASTs represent expressions. Never
  execute generated code. Identical approved knowledge and scenario inputs
  should yield consistent results without requiring an LLM.
- Keep execution generic where practical. Domain vocabulary can guide
  extraction and validation. Agreement-specific values belong in verified data.

## Development

- Inspect the repository and working tree first. Work incrementally in actual
  dependency order within the approved task. Discuss consequential assumptions,
  trade-offs and scope changes with the owner before proceeding.
- Keep changes modular and small. Technology choices and feature boundaries
  remain open until agreed. Avoid speculative infrastructure and placeholders.
- Use the repository's isolated CPython 3.15 environment as described in
  README.md. Add meaningful automated tests and run the environment's
  `python -m pytest`. Report actual results, limitations and unverified work.
- Preserve existing user changes. Access files outside the repository only
  with explicit authorization. Never commit or push without explicit instruction.
  Keep development evidence accurate.

## Documentation

The nine feature candidates are provisional. Create or update documents in
`docs/features/` as meaningful capabilities emerge and boundaries are agreed.
Keep private brainstorming, learning notes and rejected approaches outside Git.
Avoid adding documentation hierarchies without approval.

Start with the feature name as an H1, then H2 sections named **Feature Overview**
and **Technical Implementation**. Explain purpose in terms judges and developers
can understand. Use *Coming Soon* for approved future work without implementation.
As work lands, revise the relevant sections to describe actual technologies,
algorithms, decisions, challenges and limitations. Avoid trivial change logs.
