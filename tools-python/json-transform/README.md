# json-transform

Version **0.1.2** declares APDS **agentpm / 1.0.0**. The Tool uses Python 3.11+ and has no third-party Python dependencies.

Apply deterministic transformation operations to JSON objects and arrays.

## Why install it

Agents constantly need to reshape API responses and intermediate data. This tool gives you a stable transformation surface instead of bespoke glue code in every workflow.

## Inputs

- `input`: input JSON value to transform
- `operations`: ordered list of transformation operations to apply

## Outputs

- `result`: final transformed JSON value
- `applied_operations`: operations that were applied successfully
- `validation_errors`: collected validation or application errors

## Supported operations

- `pick`: keep only the specified top-level keys from an object
- `rename`: rename one top-level key to another name
- `set`: assign a value at a dot-path, creating nested objects as needed
- `delete`: remove a value at a dot-path if it exists
- `flatten`: collapse a nested object into dot-path keys
- `pluck`: extract a single value from a dot-path into a new object
- `filter_array`: keep only array items whose field matches a given value

## Develop and test

From this package directory, use uv for the local Python environment. The module entrypoint uses normal package imports; no path bootstrap is required.

```bash
uv sync --python 3.11
uv run python -m unittest discover -s tests -p 'test_*.py'
```

Create `input.json`:

```json
{
  "input": {
    "user": {
      "name": "Ada",
      "role": "admin"
    }
  },
  "operations": [
    {
      "op": "pluck",
      "path": "user.name",
      "as": "name"
    }
  ]
}
```

```bash
uv run python -u -m json_transform < input.json
agentpm lint --strict
agentpm lint --strict --apds packaged --package-root .
agentpm package --strict --machine --output /tmp/json-transform-build
```

## Install and run

After this version is published, run from a consumer workspace:

```bash
agentpm install @zack/json-transform@0.1.2
agentpm run @zack/json-transform@0.1.2 --input-file input.json
```

The CLI runs the installed Tool in its own directory. No model key or network service is needed for this Tool. Operation validation issues appear in `validation_errors` and can accompany `ok: true`. Unexpected failures emit `ok: false` with a structured error and a nonzero process status; inspect both the JSON response and the exit status.

[Source](https://github.com/agentpm-dev/agentpm-examples/tree/main/tools-python/json-transform). Published older versions remain unchanged. Installing this Tool does not run it or update other workspaces' pinned versions.
