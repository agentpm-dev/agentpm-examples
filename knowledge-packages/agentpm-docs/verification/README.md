# agentpm-docs 0.1.2 preparation verification

Prepared on December 22, 2026. **Published by the owner as `@zack/agentpm-docs@0.1.2`; clean Registry consumer verified.**
The machine receipts are [published-release.json](published-release.json), [summary.json](summary.json), [query-results.json](query-results.json), [adapter-queries.json](adapter-queries.json), [archive-contents.json](archive-contents.json) and [previous-release.json](previous-release.json).

## Frozen inputs and rights

| Included source                                                                       | Count | Immutable revision                                                           |
| ------------------------------------------------------------------------------------- | ----: | ---------------------------------------------------------------------------- |
| Complete canonical v0.2 compiler Markdown, including both JSON guides                 |    85 | Registry `370e52149e722864cecf1eca4ad4b183c3e19979`                          |
| Static category explainer                                                             |     1 | Website `cf87620539424e788b9815236dce65929f8b748c`                           |
| Normative APDS README, schema, semantics and rule index                               |     4 | CLI `e308bfefb880f2a3a96cc08f4f87d61d3c55a76a` (`apds-v1.0.0` peeled commit) |
| APDS conformance README, semantic cases and twelve representative cases               |     3 | Same immutable APDS commit                                                   |
| Approved minimal Harness, Node/Python hosts, Devwork LangGraph and MCP bridge READMEs |     5 | Examples `693f813eabebf208677e7b36e74a08a0e4cca36e`                          |

All 98 sources have owner, role, revision, original/normalized hashes, public citation URI, transformation and redistribution basis in the frozen source manifest. Complete normalized text, original normative bytes, source policy and license notices are included in the declared provenance file, so the installed archive remains self-contained even though working-tree snapshot directories are not automatically collected.

Official documentation and static explainer text use the owner-approved redistribution boundary; this does not assign an MIT license to private implementation. APDS and the five examples retain their pinned MIT notices. Private implementation, operations, credentials, live selectors, historical v0.1 instructions and arbitrary publisher READMEs are excluded. The future Developer-specific corpus remains deferred.

APDS governs portable semantics; versioned product documentation governs its product scope; edition-pinned compiled recipes govern tutorial steps. Examples and category framing illustrate those contracts. Retrieval score does not establish authority. Unchanged verified example bodies reuse M17C/D and final model-migration evidence rather than claiming another full execution of every example.

### Post-review source amendment

The accepted documentation baseline was `44f630988a96fc12a6790d6a8b4b3342695721ea20c7b6086629d25e66752c1b`. Retrieval exposed one stale authored command: Run with Harness linked Template 0.1.3 but invoked 0.1.2. Local Registry commit `370e52149e722864cecf1eca4ad4b183c3e19979` fixes only that command to the already verified published 0.1.3. The owner still needs to push that local correction. Two API guide tests and 62 Web docs SSR/Markdown tests pass; the Web edition fixture was refreshed.

Current frozen edition: `b0992a2103aa0afb1071dc356aeef5120741bf6f69f129083550e97e1585be3e`. This records a factual amendment; the original owner/Claude approval is not silently reassigned to the new digest. The subsequent Knowledge handoff review is recorded in [review.json](review.json). Final release/promotion approval remains separate.

## Actual preparation and archive checks

- CLI: local `agentpm 0.1.49` candidate. This is not a claim that 0.1.49 or SDK 0.1.19 has been released.
- 98 sources, 2,222 chunks and 2,222 normalized little-endian float32 rows of 1,536 dimensions, using `openai/text-embedding-3-small` and cosine similarity.
- The final corpus embedding request used 467,459 input tokens; discarded earlier extraction/embedding attempts remain in ignored local evidence and are not relabeled as final usage.
- Real CLI `knowledge build`, `lint`, `knowledge inspect`, source `publish --dry-run` and `package` pass. The real extracted archive also passes packaged-scope APDS lint and fresh-index inspection.
- All bundled source hashes and original normative content hashes agree; actual source/archive query results are identical. Archive members contain no private environment/cache/operation files or actual local embedding credential.
- Fifteen credential-free unit contracts pass. They cover source paths/drift, compiler heading completeness and code fences, original/normalized source completeness, actual citation targets, duplicate accessibility-copy removal, response row order/dimensions/finiteness, vector layout, hashes and normalization.
- The new Examples Knowledge-contract workflow runs those tests without private repositories or credentials. Independent Knowledge review has passed (owner-reported); hosted CI for this new work remains pending. Prior all-passed CI predates it.

Tested archive: `.verification/build/agentpm-docs-0.1.2.tar.gz`, **12,273,898 bytes**.

```text
sha256:e905a4cfd369804b7a75d38b3fb3da875c077c070c85dafd37f7be768677feeb
```

## Actual query observations

Each question was embedded with the matching model and passed to the actual CLI. The suite used top five and the manifest default threshold 0.35, with full returned text/citations and no postfilter or manual result substitution. Seventeen of nineteen source/term expectations passed. These are diagnostic checks, not a benchmark proving complete synthesized answers. The table records relevance reviewed in the returned passages.

| Query ID                | Source/term check | Observed relevance or limitation                                                                                                                                     |
| ----------------------- | ----------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `first-run`             | **Review**        | Partial: correct Try guide and install/preflight/TUI steps; credential instruction is absent from these five passages.                                               |
| `build`                 | Pass              | Relevant authored init and Tool dependency passages; inspect the complete guide for all later steps.                                                                 |
| `template`              | Pass              | Correct pinned scaffold command, prerequisites and generated-project instructions.                                                                                   |
| `component-choice`      | Pass              | Correct job-based choice and Knowledge/Memory distinction.                                                                                                           |
| `composition`           | Pass              | Correct dependency/binding distinction, with inherited Skill Tools in the returned set.                                                                              |
| `load-versus-run`       | **Review**        | Miss: general Harness/installation passages outrank the requested SDK loader explanation.                                                                            |
| `knowledge-memory`      | Pass              | Correct Blueprint-versus-runtime-record and prepared-Knowledge distinction.                                                                                          |
| `package-publish`       | Pass              | Correct package, dry-run, saved-build and publication boundaries.                                                                                                    |
| `apds-no-loop`          | Pass              | The official APDS guide and pinned semantic case H explicitly cover valid no-Loop definitions and separate Runner strategy; other neighboring rules are less useful. |
| `apds-selector`         | Pass              | Correct normative standard declaration and schema association passages.                                                                                              |
| `category`              | Pass              | Correct complete-agent reuse explanation; category framing is not normative.                                                                                         |
| `node-host`             | Pass              | Correct pinned Node host README prerequisites, callback surface and preflight commands.                                                                              |
| `python-host`           | Pass              | Correct pinned Python host README prerequisites, callbacks and preflight commands.                                                                                   |
| `mcp-bridge`            | Pass              | Correct MCP import/phase/configuration and runnable bridge guide.                                                                                                    |
| `langgraph`             | Pass              | Correct pinned Devwork README, outside-Harness graph and installed Component inspection.                                                                             |
| `minimal-harness`       | Pass              | Correct current Agent pin, TUI and headless commands.                                                                                                                |
| `conformance-case`      | Pass              | Correct rejected binding case and expected APDS-BIND-001 evaluation; expectation is not a new validator execution.                                                   |
| `load-agent-definition` | Pass              | Focused follow-up retrieves loadAgent return/reference definitions and a real usage example.                                                                         |
| `first-run-key`         | Pass              | Focused follow-up retrieves the Try guide credential command and check.                                                                                              |

The two failures remain in the checked-in question set. `query_examples.py` deliberately exits 1 while either expectation is unmet. Broad multi-part questions do not always retrieve every necessary step within five chunks; focused follow-ups locate the missing credential and loader passages. Do not claim a broad question was answered merely because all neighbors came from the right guide.

A separate live CLI `--embedding-command` query for the Node `loadAgent` definition succeeded using the source adapter; all five hits were in the Node SDK reference. The exact documented `uv run` adapter command also retrieved the Template guide for the README scaffold question. This verifies query-time embedding plus retrieval, not only reuse of precomputed query vectors.

## Historical release preservation

Actual clean installation of `@zack/agentpm-docs@0.1.1` used `--require-signature --require-attestation`; subsequent `--frozen` replay retained the same lock integrity and all six installed file hashes. The tracked receipt preserves those results. Lock archive integrity: `aefe7fb3cb019e4e42dd791ecddfad84e8bd9b356cf6a95140c5d858a51616ef`. No previous release was republished or edited.

Old v0.1 source copies are removed from the new package working tree; they remain in Git history and the independently installed historical release. Its legacy-inferred standard is recorded rather than rewritten.

## Published release and remaining acceptance

The owner published `@zack/agentpm-docs@0.1.2`. A fresh CLI consumer installed
it with `--require-signature --require-attestation` and passed frozen replay.
The Registry lock records the exact tested archive:

```text
sha256:e905a4cfd369804b7a75d38b3fb3da875c077c070c85dafd37f7be768677feeb
```

All eight installed files match the candidate byte for byte. Installed-spec
inspection, packaged-scope APDS lint, fresh index/build metadata, all 98 source
records, the complete source bundle, 2,222 vectors/chunks and the edition digest
match. All nineteen CLI query results match the recorded candidate results,
including passages, scores and citations; installed-spec query lookup works too.
The same two broad-query limitations remain, with seventeen source/term matches.
The historical 0.1.1 release was rechecked after publication; its six original
file hashes and frozen lock integrity remain unchanged.

The [published release receipt](published-release.json) records actual installed
hashes, exact release identity, trust requirements, frozen replay and retrieval
parity. `scripts/verify_published.py` repeats these CLI-driven checks against a
new consumer without generating installed state or making another embedding
request. From this package, with the candidate evidence and cached query vectors:

```bash
uv run python scripts/verify_published.py \
  --query-vectors .verification/queries-final
```

The owner reports Knowledge-specific review passed; [review.json](review.json) binds that report to the verified release and edition. New hosted CI remains open. The v0.2
citation destinations become public with the coordinated docs publication;
staged/private API URLs are not published as citations. CLI/SDK distribution
checks, actual status dates, explicit documentation deployment/promotion,
production acceptance and final Stage 2 signoff are separate remaining gates.

## Reproduce verification

From this package, after `uv sync`:

```bash
uv run python -m unittest discover -s tests -p 'test_*.py' -v
# Requires OPENAI_API_KEY in your terminal; records actual misses too.
uv run python scripts/query_examples.py
```

After a query run, the retained vectors can verify both source and archive without another provider request:

```bash
uv run python scripts/verify_candidate.py \
  --query-vectors .verification/queries
```

`scripts/verify_previous.py` records the old trusted install; `--recheck` uses frozen replay and compares the original receipt. Source refresh and corpus regeneration commands are in the package root README. Do not refresh approved inputs or rebuild the publish candidate after its final review without updating the receipts and repeating affected checks.
