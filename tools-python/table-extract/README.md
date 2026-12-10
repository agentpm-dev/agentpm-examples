# table-extract

Extract structured tables from HTML or CSV sources into normalized rows and columns.

## Why install it

Research workflows frequently encounter useful data trapped in tables. This tool gives agents a portable table extraction primitive without requiring a full scraping stack.

## Inputs

- `source_type`: `html`, `csv`, or `auto`
- `path`: optional local file path for the source
- `html_text`: optional raw HTML content
- `csv_text`: optional raw CSV content
- `table_index`: zero-based table index for HTML extraction
- `header_row`: whether the first row should be treated as the header

## Outputs

- `tables`: extracted tables with columns and rows
- `detected_count`: number of tables detected in the source
- `warnings`: extraction warnings
- `metadata`: summary metadata about the extraction

## Local development

Requires Python **3.11 or newer**, `uv`, and an APDS-aware AgentPM CLI. From this directory, `uv run` prepares the local development environment. The installed Tool uses Python's module entrypoint from its package root and has no third-party Python dependencies.

```bash
uv run python -m unittest discover -s tests -p 'test_*.py'
```

## Example invocation

```bash
uv run python -u -m table_extract < input.json
```

With input.json containing:

```json
{
  "html_text": "<table><tr><th>Name</th></tr><tr><td>Ada</td></tr></table>",
  "source_type": "html"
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
agentpm install @zack/table-extract@0.1.1
agentpm run @zack/table-extract@0.1.1 --input-file input.json
```

Use input matching the example above. Provide inline content as above, or use an absolute local file path as supported by the input schema.

[Source package](https://github.com/agentpm-dev/agentpm-examples/tree/main/tools-python/table-extract)
