# AutoR² research audit workspace

An evidence-first Codex research workflow for AutoResearch in IR and recommender systems, targeting the user-supplied AutoR² / WSDM 2027 workshop brief.

**Status:** project scaffold ready; research has not run. No literature claims or opportunities are presented as verified.

## Run in a managed Codex environment

Use Python 3.10+ (3.12 recommended), Git, and internet access to scholarly sources. This project has no Python package dependencies and needs no API keys when run by Codex.

1. Select this repository, branch `main`, when configuring the managed environment.
2. Set the setup command to `bash scripts/setup.sh` from the repository root.
3. Allow internet access for literature discovery and primary-source reading. Typical sources include arxiv.org, export.arxiv.org, doi.org, api.crossref.org, openreview.net, proceedings.mlr.press, aclanthology.org, dl.acm.org, and github.com. Publisher redirects may require additional domains.
4. Start a Codex task in that environment with:

   > Read AGENTS.md and prompts/audit.md. Execute the research audit, starting with the literature audit. Save evidence records and the final four-section report in this repository. Do not proceed to gap analysis until the audit and spot-checks are complete.

`prompts/audit.md` contains the complete research workflow, workshop themes, ranking rubric, and required output structure. Codex performs the research using its search/source-reading capabilities; the Python scripts validate evidence-record structure. This is not a standalone LLM agent executable.

## GitHub Codespaces alternative

The checked-in `.devcontainer/devcontainer.json` provides a Python 3.12 environment and runs the same setup checks. From GitHub, use **Code → Codespaces → Create codespace on main**. Codespaces provides the tools and files; running the research still requires a configured research assistant or manual source analysis. No Codespace is started automatically.

## Evidence workflow

1. Log searches in `data/search-log.md`.
2. Copy `data/paper-template.json` into entries in `data/papers.json`; audit 8–12 papers with arXiv IDs or DOIs. Store local downloads under ignored `sources/`.
3. Use `data/spot-check-template.json` to add 2–3 checks of distinct papers to `data/spot-checks.json`.
4. Write Section 1 of `reports/audit.md` and run:

   ```sh
   python3 scripts/validate_audit.py --complete
   ```

5. Manually confirm evidence accuracy, then write the gap analysis, scored ranking, and 2–3 supporting research sketches in Sections 2–4.

The validator checks required metadata, dated source links, located quotations, verification flags, paper counts, and spot-check references. It cannot determine whether a quotation is authentic, a claim is supported, a DOI resolves, or a gap is novel. An explicit absence of author-stated limitations should be documented with evidence of the sections reviewed; never invent a limitation to fill a field.

## Check the tooling

```sh
bash scripts/setup.sh
```

The empty scaffold passes draft validation. The completion gate intentionally fails until real evidence is entered. Synthetic test fixtures are not research records.

## Current setup limitations

The initial workspace was prepared on a running managed Codex cloud computer. A saved, reusable Codex environment must be published in **Settings → Codex Cloud → Environments**; creating these files alone does not publish one. Configure the repository and setup command above there. Keep the repository private while developing the double-blind submission; verify the official CFP before submission.
