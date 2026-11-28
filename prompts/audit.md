# AutoR² research audit and opportunity analysis

Conduct a structured research audit and opportunity analysis for The First Workshop on AutoResearch for Information Retrieval and Recommender Systems (AutoR², WSDM 2027). Follow this process rigorously. Do not skip steps or generate ideas before completing the audit. Require verifiable references throughout.

## Workshop constraints supplied by the user

- Up to 5 pages including references, ACM sigconf, double-blind.
- Research, position, demo, and opinion papers are accepted.
- Verify the official CFP before submission; these constraints are user-supplied, not independently verified.

CFP themes:
1. Concept and applicability of AutoResearch for IR and RecSys: which retrieval, ranking, and recommendation problems suit automated research loops.
2. Methodology: planning multi-stage pipelines, learning from prior research experience, and the human role in offline and online loops.
3. AutoResearch-driven development: data, representations, model architecture, ranking, and online strategy iteration.
4. Infrastructure: benchmarks, executable research environments, safe access to data, compute, and production systems.
5. Evaluation of generated methods and findings and of the research agents themselves.
6. Contributions of IR and RecSys to automated scientific discovery more generally.

## 1. Literature audit — mandatory first

Identify and summarize 8–12 relevant recent papers (2023–2026) on automated scientific discovery, AI research agents, AutoML for IR/RecSys, closed-loop experiment design in ranking or recommendation, and related agentic research automation. Prioritize top IR, RecSys, NLP, ML, or agent venues and strong arXiv preprints. Record the search date, queries, inclusion/exclusion rationale, and coverage limitations in `data/search-log.md`. Search for newer 2026 work as well as established papers. Treat preprints and peer-reviewed papers distinctly. Do not fill the audit with general research agents while implying domain-specific IR/RecSys coverage.

For EVERY included paper, provide an arXiv ID or DOI. Exclude papers without either. Resolve each identifier against a primary source and check its title, authors, year, and version. Read the paper, not only secondary summaries. Extract:
- Core claim.
- Method.
- Key results with metrics, baselines, benchmark scope, and uncertainty when reported.
- Limitations or open questions explicitly stated by the authors. Record the section/page and a short supporting quotation. Separate your own criticism from author-stated limitations. If none can be found, state that explicitly and record what you checked.

Store evidence in `data/papers.json` following `data/paper-template.json`. Preserve source URLs, access dates, version identifiers, and local evidence paths where available. Do not invent quotations, numerical results, limitations, or identifiers. Flag inaccessible sources and unverified claims explicitly; do not label them verified.

After the summaries, explicitly spot-check 2–3 papers: give the identifier, the exact extracted claim, a short supporting quotation from the abstract or introduction, its location, and whether it matches. Flag any that cannot be verified. Record checks in `data/spot-checks.json`.

Identify repeated failure modes, evaluation gaps, or methodological shortcomings across multiple papers, citing each supporting paper. Distinguish shared evidence from extrapolation. Complete Section 1 and run `python3 scripts/validate_audit.py --complete` before developing Sections 2–4. A passing structural check does not establish scientific correctness: manually inspect the evidence and spot-checks as well. Resolve failed verification or exclude the affected claim/paper before using it as support downstream.

## 2. Gap analysis

Based solely on audited papers, identify concrete under-addressed problems relative to the CFP themes. Distinguish crowded problems from those with thin or inconsistent evidence within the audited corpus; do not claim global absence from a limited search. Cite supporting paper identifiers for every gap. Identify gaps suited to existing-results analysis, public-artifact re-analysis, position papers, or negative-result analyses instead of new large-scale experiments.

## 3. Opportunity ranking

Score every gap from 1 (weak) to 5 (strong) on each criterion, with a short evidence-based justification:
1. How explicitly existing work calls it out.
2. Feasibility as a focused short paper using existing results, artifacts, or position/negative-result framing.
3. Fit to explicit AutoR² themes.
4. Fit to a RecSys-plus-agents background: ranking, preference optimization, tool-use robustness, or related systems experience.

Use equal weights unless explaining another choice. Show the four scores and their total; avoid treating subjective scores as measurements. Select the top 2–3 gaps for deeper treatment.

## 4. Detailed research questions and supporting sketches

For each selected gap provide:
- A precise, short-paper-sized research question: position, negative-result analysis, re-analysis, or narrowly scoped empirical claim.
- Minimal supporting design: existing results, public datasets/artifacts (verify availability), baselines, or argument structure.
- What positive, negative, and mixed results would each contribute.
- Key novelty and validity risks, including missing logs, selection bias, benchmark leakage, metric mismatch, and confounds where supported by evidence.

## Deliverable

Write `reports/audit.md` in this exact order:
1. Literature audit: structured summaries, identifiers, spot-checks, cross-paper failure modes.
2. Gap analysis.
3. Ranked opportunities with four criterion scores.
4. Detailed research questions and supporting sketches for the top gaps.

Do not generate full paper outlines before the audit and analysis are complete. Be critical rather than promotional. Begin with the literature audit. Cite specific papers with arXiv IDs or DOIs. No production-system access or large-scale experiment is needed for this task.
