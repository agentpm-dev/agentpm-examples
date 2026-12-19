# support-assistant-workspace

`support-assistant-workspace` is a published AgentPM workflow template for bootstrapping a multi-manifest support workspace.

It generates a local project that:

- synthesizes the root `agent.json` as a normal single-agent manifest
- synthesizes the root `agent.json` with a published support Loop dependency
- installs a published context-mode Knowledge package for support-response guidance
- installs a published Memory Blueprint for durable support-state structure
- installs a published Instruction Profile for durable support-response behavior
- adds extra local agent manifests under `agents/`
- records a published agent root in `agentpm.workspace.json`
- writes a workspace-level `agent.lock`
- includes a small Python entrypoint plus `pyproject.toml` for the workspace example
- gives users a structured starting point for future app-level orchestration without pretending AgentPM already has recursive agent orchestration semantics

## SDK compatibility update

Version **0.1.10** generates apps with SDK **0.1.17+** and requires AgentPM CLI
**0.1.43+** on PATH (or configured through `AGENTPM`). This release preserves the SDK interfaces and updates the declared package dependencies.

## Workspace shape

The generated project includes:

- root `agent.json`
- `agentpm.workspace.json`
- `agent.lock`
- `agents/answer-drafter.agent.json`
- `agents/escalation-reviewer.agent.json`
- `app/main.py`
- `sample-inputs/support-thread.md`

## Published and local roles

This template intentionally combines:

- a published Loop package:
  - `@zack/support-escalation-loop@0.1.1`
- a published Knowledge package:
  - `@zack/support-response-handbook@0.1.1`
- a published Memory Blueprint package:
  - `@zack/support-customer-state@0.1.1`
- a published Instruction Profile package:
  - `@zack/support-response-style@0.1.1`
- a published agent root:
  - `@zack/ops-console@0.1.7`
- local generated agents:
  - `answer-drafter`
  - `escalation-reviewer`

That demonstrates the real AgentPM workspace model:

- template-declared Loop, Knowledge, Memory, and Profile dependencies are installed and synthesized into the generated root `agent.json`
- published agent roots live in `agentpm.workspace.json`
- local agents live under `agents/`
- normal `kind: "agent"` manifests do not gain recursive `agents[]`

## Variables

This template currently uses:

- `project_name`
- `workspace_label`
- `sample_thread_path`

## Local development

From this template package directory:

```bash
agentpm lint
```

To verify the scaffold locally before publish:

```bash
agentpm new . ../support-assistant-workspace-test --var workspace_label="Support Workspace"
```

After publish, generate a test project with:

```bash
agentpm new @zack/support-assistant-workspace@0.1.10 my-support-workspace --var workspace_label="Support Workspace"
```

## Release dependency pins

- `@zack/summarize-text@0.1.11`
- `@zack/support-response-handbook@0.1.1`
- `@zack/support-customer-state@0.1.1`
- `@zack/support-escalation-loop@0.1.1`
- `@zack/support-response-style@0.1.1`
- `@zack/ops-console@0.1.7`

The packaged local Agent definitions also select:

- `answer-drafter`: `@zack/translate-text@0.1.5`
- `escalation-reviewer`: `@zack/sentiment-analysis@0.1.6`

The local role definitions retain their own `0.1.0` versions. Workspace
installation resolves these Tools alongside the root and published Agent graph;
including local roles does not execute or recursively orchestrate them.

These are the exact published package versions requested by this Template.
`agentpm new` installs dependencies and records the resolved workspace; it does
not execute the suggested commands or configure provider credentials.

This Template declares APDS `agentpm / 1.0.0`. Generated root and packaged local
Agent definitions retain their own identities; scaffolding does not make them
Runner-ready. Existing generated projects are updated separately.
