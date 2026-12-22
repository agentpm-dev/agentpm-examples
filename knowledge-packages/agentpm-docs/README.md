# agentpm-docs

`agentpm-docs` is a prepared vector Knowledge package for retrieving AgentPM
concepts, authoring guidance, product contracts and worked examples with citations.
Version **0.1.2** contains **98 sources and 2,222 chunks**.

## Sources

- All 85 canonical v0.2 documentation pages, including the complete compiled
  Try/Template walkthroughs and the Build guide.
- The static Agent Package Management explainer, with live featured-package state
  and navigation chrome excluded.
- Pinned APDS 1.0.0 README, JSON Schema, semantics, rule index and conformance
  guidance, plus a curated representation of twelve fixture cases. Fixture
  expectations are reference material, not a replacement for the standard.
- Five verified example guides: minimal Harness, Node/Python SDK hosts, Devwork
  LangGraph and the MCP bridge.

Each source records its owner, role, immutable revision, source/normalized hashes,
public URI, redistribution basis and transformation. APDS governs portable
contract semantics; the official docs govern versioned product usage; compiled
recipes govern their tutorial steps. Examples and the explainer illustrate those
contracts. Retrieval score does not establish authority.

Archived v0.1 guidance, arbitrary publisher READMEs, private implementation and
operations, credentials, live selectors and the future Developer-specific source
corpus are excluded. The previous published version remains unchanged.

## Query the installed package

Install this release after it is published:

```bash
agentpm install @zack/agentpm-docs@0.1.2
agentpm knowledge inspect @zack/agentpm-docs@0.1.2
```

Queries require an embedding compatible with `openai/text-embedding-3-small`,
1536 dimensions and cosine similarity. The corpus contains prepared vectors;
query-time embedding still requires access to the configured provider.

The source repository includes a small OpenAI embedding adapter. From this
package's source directory, run `uv sync`, set `OPENAI_API_KEY` in your terminal,
and query with the command below. Run the installation above from that same
directory so the query can find its installed graph.

```bash
agentpm knowledge query @zack/agentpm-docs@0.1.2 \
  "How do I scaffold a project from a Template?" \
  --embedding-command "uv run python scripts/openai_embeddings.py adapter" \
  --top-k 5 --include-text --include-metadata --json
```

Try questions such as:

- How do I install and run my first Agent Package?
- Does `loadAgent` execute an Agent Package?
- How do Knowledge and Memory Blueprints differ?
- What do `agentpm package`, `publish --dry-run` and `publish --build` do?
- Under APDS, can an Agent Package omit a Loop?

Inspect `source_uri` and the chunk's `citation_uri`, role and revision alongside
the returned text. A retrieved example is not proof that every environment can
run it. v0.2 citation URLs require the coordinated documentation publication.

## Reproduce the corpus

The preparation scripts, source plan, tests and working-tree snapshots live here
in the Examples repository. Ordinary consumers do not need the private Registry
or website repositories to query the installed package.

Requirements for corpus preparation: Python 3.11+, `uv`, the AgentPM CLI, and an
OpenAI credential for embeddings. Frozen source text is committed under
`knowledge/source-docs/v0.2/`, `knowledge/source-text/` and
`knowledge/source-originals/`.

```bash
uv sync
uv run python scripts/build_corpus.py
# Set OPENAI_API_KEY in the same terminal before embedding.
uv run python scripts/openai_embeddings.py chunks-to-f32 \
  --chunks knowledge/chunks.jsonl \
  --output knowledge/embeddings/default.f32 \
  --receipt knowledge/provenance/embedding-receipt.json
# Bind the new embedding receipt into the packaged provenance.
uv run python scripts/build_corpus.py
agentpm knowledge build
agentpm lint
agentpm knowledge inspect .
uv run python -m unittest discover -s tests -p 'test_*.py'
```

`agentpm knowledge build` derives counts, hashes and the local index metadata.
The embedding script batches requests, validates response indices/dimensions,
normalizes vectors and writes little-endian float32 rows in chunk order.
The receipt records actual token usage and binds vectors to the chunk file.

### Refresh the frozen inputs

Maintainers refreshing sources need sibling `agentpm-api`, `agentpm-web`,
`agentpm` and `agentpm-examples` checkouts at the exact revisions recorded in
`source-plan.json`. The Registry's `.venv` must contain its compiler dependencies;
the website's Node dependencies must be installed. These repositories are read
only by the collectors. All new export/freeze/chunking tools live in this package.

```bash
uv run python scripts/freeze_sources.py
```

The freeze rejects changed source trees and unexpected edition digests. It calls
the actual Registry compiler for full Markdown and renders the static explainer
from its source. It does not scrape React tags or maintain another guide renderer.
Changing the approved source plan requires a new review and freeze. After a
refresh, rebuild the corpus, embeddings and index together before publication.

### Packaged source provenance

AgentPM packages the Knowledge files declared by the manifest. Working-tree
snapshot directories are not automatically installed. The declared
`knowledge/provenance/sources-manifest.json` therefore includes a self-contained
`source_bundle` with the complete normalized text, original normative bytes,
license notices and hashes. There is one indexed canonical source per document;
original and normalized copies are not embedded as competing sources.

## Retrieval and publication checks

`query-examples.json` contains the source/term expectations for example queries.
Run the actual CLI suite with your embedding credential:

```bash
uv run python scripts/query_examples.py
```

The suite retains full returned text, scores, citations and any misses under the
ignored `.verification/queries/` directory. It checks the manifest's default
threshold and five results without a postfilter. Source/term checks help identify
regressions; human review still determines whether a passage answers the question.

The current checked suite returns the expected source/text for 17 of 19 queries
at top five. Two broad questions need refinement: the first-run question retrieves
the right guide but not the credential variable, and the combined loader/Runner
question favors general Harness guidance. Focused follow-ups retrieve the
credential instructions and `loadAgent` definition. The script reports these as
`REVIEW` and exits nonzero; it does not relabel them as passes. Full results and
interpretation are in `verification/README.md`.

Before publishing:

```bash
agentpm publish --dry-run
agentpm package --output .verification/build
```

Inspect and query the actual extracted archive too. Publish only a new version;
never overwrite a historical release. After publication, repeat inspection and
retrieval through a clean Registry installation.

[Source and preparation tools](https://github.com/agentpm-dev/agentpm-examples/tree/main/knowledge-packages/agentpm-docs)
