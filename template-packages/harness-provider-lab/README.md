# harness-provider-lab

Version **0.1.3** declares APDS **agentpm / 1.0.0**.

`harness-provider-lab` is a publishable AgentPM workflow template for users who want to see every main Harness provider bridge running from local process services.

Generated apps use a local root `agent.json` that depends on published packages:

- `@zack/react-loop@0.1.1`
- `@zack/agentpm-docs@0.1.1`
- `@zack/devwork-maintainer-guide@0.1.1`
- `@zack/support-customer-state@0.1.1`

The generated `agentpm.harness.json` wires process-hosted ModelRuntime, EmbeddingProvider, external KnowledgeRuntime, external MemoryRuntime, and approval controller services.

## What It Demonstrates

- a deterministic process ModelRuntime that proposes canonical Harness actions
- a process EmbeddingProvider for the local `@zack/agentpm-docs` vector Knowledge package
- a process KnowledgeRuntime for a published vector Knowledge package
- a process MemoryRuntime for a published Memory Blueprint
- environment-based credential projection with no literal credentials in Harness config or package metadata
- the difference between the quick-start embedding template and a serious provider-integration lab

## Generate Locally

From the repository root:

```bash
agentpm new ./template-packages/harness-provider-lab/agent.json /tmp/harness-provider-lab-check
cd /tmp/harness-provider-lab-check
cp .env.local.example .env.local
pnpm install
pnpm setup:bindings
agentpm harness --json
```

Set `OPENAI_API_KEY` in `.env.local` before the full run. The model process is deterministic, but its embedding requests use OpenAI and may incur charges. Preflight does not necessarily exercise an embedding request.

## Publish Checks

```bash
agentpm lint
agentpm publish --dry-run
```

The source for this Template package can be found [here](https://github.com/agentpm-dev/agentpm-examples/tree/main/template-packages/harness-provider-lab).

## Release dependency pins

- `@zack/agentpm-docs@0.1.1`
- `@zack/devwork-maintainer-guide@0.1.1`
- `@zack/support-customer-state@0.1.1`
- `@zack/react-loop@0.1.1`

These are the exact published package versions requested by this Template.
`agentpm new` installs dependencies and records the resolved workspace; it does
not execute the suggested commands or configure provider credentials.

This Template declares APDS `agentpm / 1.0.0`. Generated root and packaged local
Agent definitions retain their own identities; scaffolding does not make them
Runner-ready. Existing generated projects are updated separately.
