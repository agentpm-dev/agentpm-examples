# markdown-chunk

Split markdown or plain text into deterministic chunks with heading context and offsets.

## Why install it

Chunking is a repeated preprocessing step for retrieval, summarization, and memory ingestion. This tool gives you a portable chunk contract instead of one-off chunking logic per agent.

## Inputs

- `text`: markdown or plain text to chunk
- `strategy`: `heading`, `paragraph`, or `hybrid`
- `max_chars`: target maximum characters per chunk
- `overlap`: trailing character overlap carried into the next chunk when a split occurs
- `source_id`: optional source identifier copied into emitted chunks

## Outputs

- `chunks`: ordered chunk list with text, heading path, offsets, char count, and stable ID
- `metadata`: summary information including chunk count, strategy, overlap, and fallback order

## How it chunks

The tool tries to preserve structure first, then falls back only when content would exceed `max_chars`:

1. headings
2. paragraphs
3. sentences
4. fixed-size windows

When a chunk overflows, the configured `overlap` is carried into the next chunk for continuity.

## Local development

Requires Python **3.11 or newer**, `uv`, and an APDS-aware AgentPM CLI. From this directory, `uv run` prepares the local development environment. The installed Tool uses Python's module entrypoint from its package root and has no third-party Python dependencies.

The source code for this tool can be found [here](https://github.com/agentpm-dev/agentpm-examples/tree/main/tools-python/markdown-chunk)

Test:

```bash
uv run python -m unittest discover -s tests -p 'test_*.py'
```

## Example invocation

```bash
uv run python -u -m markdown_chunk < input.json
```

With input.json containing:

```json
{
  "text": "# Intro\n\nHello world",
  "strategy": "hybrid"
}
```

## Validate and package

From this directory:

```bash
agentpm lint --strict
agentpm lint --strict --apds packaged --package-root .
agentpm package --strict --machine
```

The archive includes this README and the declared runtime files. Packaging does
not publish or execute the Tool.

## Install and run

From a consumer workspace after publication:

```bash
agentpm install @zack/markdown-chunk@0.1.2
agentpm run @zack/markdown-chunk@0.1.2 --input-file input.json
```

Use input matching the example above. This Tool processes supplied text locally.
