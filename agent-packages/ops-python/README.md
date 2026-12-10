# ops-console

[![@zack/ops-console - Agent Package Card](https://agentpackagemanager.com/packages/7d07cc2a-4a6f-4b38-8726-f06dc5ca9c67/latest/card.png)](https://agentpackagemanager.com/agents/7d07cc2a-4a6f-4b38-8726-f06dc5ca9c67/vlatest/overview)

`ops-console` is an Agent Package for incident assessment, execution and review. Version **0.1.6** declares APDS **agentpm / 1.0.0** and selects `@zack/issue-triage-playbook@0.1.1`, which inherits `@zack/github-issues@0.1.2`.

## Composition and workflow

- `incident-response-loop@0.1.0` declares assess → execute → review, with revision and handoff paths.
- Direct Tools are `csv-query@0.1.5` and `json-transform@0.1.2`.
- Skills are `incident-handoff-checklist@0.1.0`, `slack-status-update@0.1.1`, and the corrected `issue-triage-playbook@0.1.1`. Their inherited Tools include `github-issues@0.1.2` and `slack-post-message@0.1.3`.
- `conversation-continuity@0.1.0` describes conversation state, recent interactions and saved notes.
- `incident-operator-style@0.1.0` provides authored communication guidance and boundaries.

The existing bindings retain global Profile and Memory-operation capabilities, phase-specific Tools/Skills/Memory spaces, and named `incident-data` / `incident-updates` MCP surfaces. `ops-context.md` is context supplied by the consuming workspace. A binding is not authorization, and an MCP grouping does not itself start a server.

Example prompts include reviewing local incident data, preparing a status update, assessing the next incident step, and drafting an operator handoff. Review and authorize live GitHub/Slack actions separately.

## Install and inspect

Use the current released AgentPM CLI, Python **3.11+** and Node **20+** for the selected Tools. After this release is published:

```bash
mkdir ops-check
cd ops-check
agentpm init --name ops-check
agentpm install @zack/ops-console@0.1.6
agentpm install --frozen
agentpm harness @zack/ops-console@0.1.6 --json
```

Review the installed manifests and generated `agent.lock`. Harness preflight does not execute a Run; missing local setup is reported separately from definition conformance. Execution requires a compatible configured Runner/model, appropriate user/conversation scopes, and supported Memory/provider capabilities. Supply `ops-context.md` with the intended local incident context; it does not grant capabilities. Installing a Memory Blueprint does not create stored conversations or schedule lifecycle operations.

The [Python operations consumer](../../agent-app-ops-python/README.md) documents its LangChain runtime, local incident fixture and provider setup. It retains its own pinned release until its separate update. Model requests can incur charges. `GITHUB_TOKEN` and `SLACK_BOT_TOKEN` are needed only for their respective live actions; published metadata does not authorize them.

## Develop and publish

[Source](https://github.com/agentpm-dev/agentpm-examples/tree/main/agent-packages/ops-python)

From this package directory:

```bash
agentpm lint --strict
agentpm lint --strict --apds packaged --package-root .
agentpm package --strict --machine --output /tmp/ops-console-build
```

Publish the new prepared version through the normal namespace/signing flow after dependency-content checks pass. Preserve existing published releases and regenerate consumer locks through real installs after publication. Publishing does not execute operations or establish local runtime readiness.
