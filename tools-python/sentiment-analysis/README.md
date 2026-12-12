# sentiment-analysis

Analyze text with VADER’s local rule-based lexicon. The Tool reads one JSON object
from stdin and writes one JSON object to stdout. No model or API credentials are
required, and the text is not sent to a hosted service.

Version **0.1.6** declares APDS **agentpm / 1.0.0**, includes this README and the
[MIT license](LICENSE), and runs the `sentiment_analysis` module from the Tool root.
VADER is declared as an interpreter dependency rather than vendored into the package.
Use Python **3.11+** and AgentPM CLI **0.1.40+** as a consumer; use CLI **0.1.45+**
for current authoring checks.

## Input and output

Input:

```json
{ "text": "This is wonderful and I love it!" }
```

Successful output has `ok: true`, a `positive`, `negative` or `neutral` label, and
VADER’s `neg`, `neu`, `pos` and `compound` scores. The existing label thresholds are
unchanged: compound greater than `0.05` is positive, less than `-0.05` is negative,
and both boundary values are neutral.

These are lexicon-based sentiment estimates, not a model evaluation or a guarantee
that context, sarcasm or every language is interpreted correctly.

## Develop and test

From this package directory:

```bash
uv sync --python 3.11
uv run --python 3.11 python -B -m unittest discover -s tests -p 'test_*.py'
```

Run locally:

```bash
uv run --python 3.11 python -u -m sentiment_analysis <<'JSON'
{"text":"This is wonderful and I love it!"}
JSON
```

The tests use the real local VADER scorer and exercise the module’s JSON protocol,
threshold boundaries and existing error envelopes. They make no provider requests.
The developer uv environment is separate from AgentPM-managed consumer runtimes.
`python-dotenv` is only a developer convenience.

## Prepare and publish

Keep the runtime requirements in `agent.json` and `pyproject.toml` synchronized.
The portable `agent.lock` records the exact dependency versions and hashes; review
and commit it with the source. No vendoring or `sys.path` bootstrap is needed.

```bash
agentpm lint --strict
agentpm publish --dry-run
git diff -- agent.json agent.lock
# When ready, publish into a namespace you own.
agentpm publish --namespace your-namespace --strict --sign
```

Use `agentpm publish --dry-run --refresh-python` only when intentionally refreshing
the recorded resolution. The builder prepares a tested archive and descriptor for
owner publication; publishing an existing version never replaces its bytes.

## Consumer use

From a consumer workspace, after this exact version is published:

```bash
agentpm install @zack/sentiment-analysis@0.1.6
agentpm run @zack/sentiment-analysis@0.1.6 --input '{"text":"This is wonderful and I love it!"}'
```

AgentPM provisions the recorded Python dependencies automatically; no consumer
uv or manual pip install is needed. If no suitable Python is available, set
`AGENTPM_PYTHON` to an absolute Python 3.11+ executable before install/run.
Installation does not execute the Tool. Valid calls return one JSON object;
existing application `ToolError` results use exit zero, while unexpected errors
use an `UNEXPECTED` error envelope and exit one.

[Source](https://github.com/agentpm-dev/agentpm-examples/tree/main/tools-python/sentiment-analysis).
Earlier published versions remain unchanged. The support Template’s nested Agent
will adopt this version only after publication and independent verification.
