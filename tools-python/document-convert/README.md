# document-convert

Convert local documents into normalized markdown or plain text with lightweight metadata.

## Why install it

Knowledge workflows need a common representation for mixed source files. This tool gives an agent a simple document normalization primitive for text, markdown, HTML, JSON, and CSV inputs.

## Inputs

- `path`: path to the local document to convert
- `to_format`: `markdown` or `text`
- `extract_metadata`: whether to include file metadata such as size and line count

## Outputs

- `path`: original file path
- `media_type`: detected media type for the input
- `content`: converted document body
- `metadata`: file and conversion metadata

## Local development

Requires Python **3.11 or newer**, `uv`, and an APDS-aware AgentPM CLI. From this directory, `uv run` prepares the local development environment. The installed Tool uses Python's module entrypoint from its package root and has no third-party Python dependencies.

The source code for this tool can be found [here](https://github.com/agentpm-dev/agentpm-examples/tree/main/tools-python/document-convert)

Test:

```bash
uv run python -m unittest discover -s tests -p 'test_*.py'
```

## Example invocation

```bash
uv run python -u -m document_convert < input.json
```

Create a local `sample.html` file, then use an `input.json` containing:

```json
{
  "path": "sample.html",
  "to_format": "markdown"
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
agentpm install @zack/document-convert@0.1.1
agentpm run @zack/document-convert@0.1.1 --input-file input.json
```

Use input matching the example above, changing `path` to the document's absolute path for `agentpm run`. The installed Tool executes from its package directory.
