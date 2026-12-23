# app-harness-minimal-agent

Minimal Harness Agent is a minimal AgentPM Harness workspace.

It installs one published Agent package, `@zack/devwork-copilot@0.1.12`, then lets the AgentPM reference Harness run that Agent from the terminal.

This checked-in app was generated from the published `harness-minimal-agent` workflow template and then kept in this repo as the canonical minimal Harness example. To create your own copy, run `agentpm new @zack/harness-minimal-agent@0.1.3 <target-dir>` instead of copying this directory.

Template source:

- [`template-packages/harness-minimal-agent`](https://github.com/agentpm-dev/agentpm-examples/blob/693f813eabebf208677e7b36e74a08a0e4cca36e/template-packages/harness-minimal-agent)

## What this workspace shows

- `agentpm new` creates a normal consumer-owned workspace.
- `agentpm.harness.json` realizes the installed Agent for local runtime execution.
- `agentpm harness` opens the interactive TUI.
- `agentpm harness --headless` runs the same Agent as a one-shot command and writes a report.
- `.agentpm-state/` is runtime state. It is safe to inspect, but it is not part of the template.

## Package graph

The Template depends directly on:

- `@zack/devwork-copilot@0.1.12`

That Agent package brings in the broader package graph:

- Loop: `@zack/devwork-triage-loop@0.1.1`
- Skill: `@zack/issue-triage-playbook@0.1.1`
- Tool through the Skill: `@zack/github-issues@0.1.2`
- Knowledge: `@zack/devwork-maintainer-guide@0.1.1`
- Memory: `@zack/devwork-maintainer-state@0.1.1`
- Profile: `@zack/devwork-maintainer-style@0.1.1`

The Agent directly includes `@zack/summarize-text@0.1.12`, which requires model credentials when invoked.

## First run

When using this checked-in source directory, first run `agentpm install` to restore its declared Agent Package and Components. A workspace created with `agentpm new` already installs them.


Create a local env file:

```bash
cp .env.local.example .env.local
```

Set `OPENAI_API_KEY` in `.env.local`, then export the file into your current shell before running Harness:

```bash
set -a
source .env.local
set +a
```

Check readiness:

```bash
agentpm harness --json
```

Open the TUI:

```bash
agentpm harness
```

Send a prompt such as:

```text
Review this generated workspace and summarize what the installed Agent can do.
```

## Headless run

For scripts, CI, or non-interactive terminals, use `--headless` instead of the TUI:

```bash
mkdir -p reports
agentpm harness \
  --headless \
  --input "Review this generated workspace and summarize what the installed Agent can do." \
  --report reports/first-run.json
```

Inspect the report path and trace path:

```bash
python3 - <<'PY'
import json
from pathlib import Path

report = json.loads(Path("reports/first-run.json").read_text())
print("terminal_status:", report.get("terminal_status"))
print("trace_path:", report.get("trace_path"))
PY
```

## Local Ollama option

If you have Ollama running locally and have pulled `llama3.1`, use the included Ollama config:

```bash
ollama pull llama3.1
agentpm harness --config agentpm.ollama.harness.json
```

For a one-shot run:

```bash
mkdir -p reports
agentpm harness \
  --config agentpm.ollama.harness.json \
  --headless \
  --input "Review this generated workspace and summarize what the installed Agent can do." \
  --report reports/ollama-first-run.json
```

## If it does not run

Start with the preflight report:

```bash
agentpm harness --json
```

Look at:

- `status`, `harness_support` and `local_readiness`
- `diagnostics`
- configured Agent, Loop, model, scope, Knowledge, Memory, and Tool entries

Common blockers for this template:

- `OPENAI_API_KEY` is missing for the default OpenAI config.
- Ollama is not running or `llama3.1` has not been pulled for `agentpm.ollama.harness.json`.
- `user` or `repository` scope was removed from `agentpm.harness.json`.
- The illustrative 4-dimensional maintainer Knowledge corpus needs a compatible embedding provider or Knowledge runtime. The supplied model configs do not configure one; a model key alone does not make the complete Agent ready.
- A prompt asks for live GitHub issue data without `GITHUB_TOKEN`.

## Common next additions

- Change the model in `agentpm.harness.json`.
- Use `agentpm.ollama.harness.json` for local model testing.
- Raise `trace.level` to `verbose` when debugging.
- Change `trace.content` from `redacted` to `full` only for local debugging or controlled environments. Secret-keyed fields are still redacted; credentials are never a phase handoff mechanism.
- Add a second AgentPM Tool to the Agent package, publish it, then install the updated Agent.
- Add an external MCP import once you want Harness to augment Agent-authored capabilities.
- Move from the TUI to `--headless` for scripts or to `--machine` when an SDK host controls the session.

## Cross-platform notes

The TUI requires a real interactive terminal. CI jobs and non-interactive shells should use `--headless` or SDK `--machine` control.

The commands above use POSIX shell syntax. In PowerShell, set environment variables with:

```powershell
$env:OPENAI_API_KEY = "..."
$env:GITHUB_TOKEN = "..."
```

## Files to know

- `agentpm.harness.json`: default OpenAI Harness runtime config.
- `agentpm.ollama.harness.json`: local Ollama Harness runtime config.
- `maintainer-context.md`: consumer context file referenced by the installed Agent bindings.
- `reports/`: local report output location for headless runs.
- `.agentpm-state/`: Harness runtime state; ignored by git.

## Updated AgentPM dependencies

This app uses the published package versions listed below. The
workspace is maintained in place, with its existing orchestration and
configuration preserved. Any generated-from description records its original
Template version; it is not a claim that custom app source was regenerated.

From this app directory, resolve the authored requests and install real artifacts:

```bash
agentpm install --require-signature --require-attestation
agentpm install --frozen --require-signature --require-attestation
```

Keep the selected `AGENTPM_PYTHON` consistent between installation and SDK/CLI
Tool calls. For example, when using the Python 3.11 uv setup, set it to the
absolute interpreter returned by `uv python find 3.11` before installing and
running Tools. App uv/pnpm dependencies remain separate from the AgentPM-managed
Tool runtime. Runtime caches and provider state stay out of source control.

Authored package requests (the CLI-generated lock records the complete resolved graph):

- `@zack/devwork-copilot@0.1.12`
