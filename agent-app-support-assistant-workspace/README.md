# agent-app-support-assistant-workspace

zack-workspace is a multi-agent support workspace generated from the published `@zack/support-assistant-workspace` workflow template.

This template is about workspace structure first, not built-in recursive orchestration.

## SDK and CLI prerequisites

Use the latest compatible AgentPM CLI and SDK releases. This workspace's current
lock contains APDS provenance fields and requires AgentPM CLI **0.1.47 or newer**;
use AgentPM SDK **0.1.17 or newer**. Install the CLI on PATH (or set `AGENTPM`
to its executable). Every SDK Tool call delegates to the CLI, including legacy
Python and Node Tools. Install the CLI in container images and CI jobs that run
this app.

## What this workspace shows

The generated project includes three different role shapes:

- root `agent.json`
  - synthesized by `agentpm new`
  - the primary local workspace agent
  - owns the direct `@zack/summarize-text` dependency declared by the template
  - includes the published `@zack/support-escalation-loop` Loop dependency declared by the template
  - includes the published `@zack/support-response-handbook` Knowledge dependency declared by the template
  - includes the published `@zack/support-customer-state` Memory Blueprint declared by the template
  - includes the published `@zack/support-response-style` Instruction Profile declared by the template
- published agent root
  - `@zack/ops-console`
  - recorded in `agentpm.workspace.json`
- local generated agents
  - copied from this template package
  - `agents/answer-drafter.agent.json`
  - `agents/escalation-reviewer.agent.json`

## Important model

This workspace uses the real AgentPM multi-manifest shape:

- root `agent.json`
- local `agents/*.agent.json`
- `agentpm.workspace.json`
- workspace-level `agent.lock`

What it does **not** do:

- it does not add recursive `agents[]` to normal runtime manifests
- it does not assume AgentPM is auto-orchestrating agent-to-agent execution for you

Instead, it gives you a structured project that you can extend with normal application code later.

The template package itself only scaffolds the extra local manifests under `agents/`. The generated root `agent.json` is still synthesized by `agentpm new`.

The generated root agent also carries the published Loop package:

- `@zack/support-escalation-loop`
  - a support-oriented Loop package for triage, draft response, and escalation handoff control flow

The generated root agent also carries the published Knowledge package:

- `@zack/support-response-handbook`
  - a context-mode handbook for support-response tone, escalation rules, and reusable message templates

The generated root agent also carries the published Memory package:

- `@zack/support-customer-state`
  - a simple durable support-state document contract for carrying stable customer context across support sessions

The generated root agent also carries the published Profile package:

- `@zack/support-response-style`
  - a durable support-response behavior package for tone, ownership, boundaries, and next-step guidance

## Suggested role breakdown

- root agent:
  - support coordinator / workspace entrypoint
  - direct owner of the installed support escalation loop package
  - direct owner of the installed support-response handbook context package
  - direct owner of the installed support customer state memory package
  - direct owner of the installed support-response style profile package
- published `@zack/ops-console` agent:
  - external operational context and reusable packaged behavior
- local `answer-drafter` agent:
  - workspace-owned drafting / response shaping role
- local `escalation-reviewer` agent:
  - workspace-owned escalation review role

## Setup

```bash
cp .env.example .env.local
agentpm install
uv sync
```

Set:

- `OPENAI_API_KEY`

## Run the illustrative example

```bash
uv run python app/main.py
```

The example code is intentionally minimal. It uses the root workspace tool set and comments to explain how you could grow this workspace into richer orchestration later.
It also prints the installed Loop, Knowledge, Memory, and Profile package details so you can confirm the template-driven dependencies were resolved correctly.

## Sample support thread

The scaffold includes a local support thread at:

```text
sample-inputs/support-thread.md
```

The illustrative script uses that sample file so you can see the workspace in action without Slack or other external credentials.

## How to extend this workspace

Common next steps:

- edit `agents/*.agent.json` to refine local roles
- edit the root `agent.json` to change the coordinator’s direct tools, Loop dependency, Knowledge dependencies, Memory dependencies, or Profile dependencies
- run `agentpm install` after manifest edits to regenerate `agent.lock`
- add normal application code that decides when each local or published agent role should be used

## Files to inspect first

- `agentpm.workspace.json`
- `agent.json`
- `agents/answer-drafter.agent.json`
- `agents/escalation-reviewer.agent.json`
- `app/main.py`
- `pyproject.toml`

## Tests

```bash
python3 -m unittest discover -s tests -p 'test_*.py'
```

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

- `@zack/support-response-handbook@0.1.1`
- `@zack/support-customer-state@0.1.1`
- `@zack/support-escalation-loop@0.1.1`
- `@zack/support-response-style@0.1.1`
- `@zack/summarize-text@0.1.11`
- `@zack/ops-console@0.1.7`
- `@zack/sentiment-analysis@0.1.6`
- `@zack/translate-text@0.1.5`
