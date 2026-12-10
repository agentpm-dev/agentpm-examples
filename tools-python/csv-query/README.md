# csv-query

Version **0.1.5** declares APDS **agentpm / 1.0.0**. The Tool uses Python 3.11+ and has no third-party Python dependencies.

Query CSV data with structured filter, sort, select, and aggregate operations.

## Why install it

CSV handling shows up constantly in ops and analyst workflows. This tool gives agents a safe, predictable query surface without embedding ad hoc dataframe code into each app.

## Inputs

- `path`: path to a local CSV file
- `csv_text`: raw CSV content passed directly to the tool
- `select`: subset of columns to keep in the output
- `filter`: filter conditions such as `eq`, `gt`, or `contains`
- `sort`: sort operations with column and optional direction
- `limit`: maximum number of rows to return
- `group_by`: columns used to group rows before aggregation
- `aggregations`: aggregate calculations such as `count`, `sum`, `avg`, `min`, and `max`

## Outputs

- `columns`: output column names
- `rows`: resulting rows after query operations
- `row_count`: number of rows returned
- `summary`: aggregate or grouping summary information

## Develop and test

From this package directory, use uv for the local Python environment. The module entrypoint uses normal package imports; no path bootstrap is required.

```bash
uv sync --python 3.11
uv run python -m unittest discover -s tests -p 'test_*.py'
```

Create `input.json`:

```json
{
  "csv_text": "name,score\nA,2\nB,5",
  "filter": [
    {
      "column": "score",
      "op": "gt",
      "value": "2"
    }
  ]
}
```

```bash
uv run python -u -m csv_query < input.json
agentpm lint --strict
agentpm lint --strict --apds packaged --package-root .
agentpm package --strict --machine --output /tmp/csv-query-build
```

## Install and run

After this version is published, run from a consumer workspace:

```bash
agentpm install @zack/csv-query@0.1.5
agentpm run @zack/csv-query@0.1.5 --input-file input.json
```

The CLI runs the installed Tool in its own directory. Use an absolute file path for `path`; inline `csv_text` needs no filesystem setup. No model key or network service is needed for this Tool. Application-level failures retain `ok: false` with a structured error; inspect the JSON response as well as the process status.

[Source](https://github.com/agentpm-dev/agentpm-examples/tree/main/tools-python/csv-query). Published older versions remain unchanged. Installing this Tool does not run it or update other workspaces' pinned versions.
