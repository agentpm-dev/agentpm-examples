# {{ project_name }}

{{ workspace_label }} is a multi-agent support workspace generated from the published `@zack/support-assistant-workspace` workflow template.

This template is about workspace structure first, not built-in recursive orchestration.

## SDK and CLI prerequisites

Use AgentPM SDK **0.1.17 or newer** and install AgentPM CLI **0.1.43 or newer**
on PATH (or set `AGENTPM` to its executable). Every SDK Tool call delegates to
the CLI, including legacy Python and Node Tools. Install the CLI in container
images and CI jobs that run this app.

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

The generated root agent also carries the template's published Loop dependency:

- `@zack/support-escalation-loop`
  - a support-oriented Loop package for triage, draft response, and escalation handoff control flow

The generated root agent also carries the template's published Knowledge dependency:

- `@zack/support-response-handbook`
  - a context-mode handbook for support-response tone, escalation rules, and reusable message templates

The generated root agent also carries the template's published Memory dependency:

- `@zack/support-customer-state`
  - a simple durable support-state document contract for carrying stable customer context across support sessions

The generated root agent also carries the template's published Instruction Profile dependency:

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

## Sample support thread

The scaffold includes a local support thread at:

```text
{{ sample_thread_path }}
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

## Release dependency pins

- `@zack/summarize-text@0.1.11`
- `@zack/support-response-handbook@0.1.0`
- `@zack/support-customer-state@0.1.0`
- `@zack/support-escalation-loop@0.1.0`
- `@zack/support-response-style@0.1.0`
- `@zack/ops-console@0.1.6`

The packaged local Agent definitions also select:

- `answer-drafter`: `@zack/translate-text@0.1.5`
- `escalation-reviewer`: `@zack/sentiment-analysis@0.1.6`

The local role definitions retain their own `0.1.0` versions. Workspace
installation resolves these Tools alongside the root and published Agent graph;
including local roles does not execute or recursively orchestrate them.

These are the exact published package versions requested by this Template.
`agentpm new` installs dependencies and records the resolved workspace; it does
not execute the suggested commands or configure provider credentials.
