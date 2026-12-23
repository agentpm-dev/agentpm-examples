# harness-embedding-provider

Version **0.1.4** declares APDS **agentpm / 1.0.0**.

`harness-embedding-provider` is a publishable AgentPM workflow template for users who want to run Harness with a local SDK-hosted embedding provider.

Generated apps use a local root `agent.json`. The local Agent depends on the published `@zack/react-loop@0.1.1` Loop and the refreshed published `@zack/agentpm-docs@0.1.1` Knowledge package, while `agentpm.harness.json` maps that Knowledge package's vector embedding spec to the Node host provider in `src/main.ts`.

## SDK compatibility update

Generated apps use SDK **0.1.17+** and require AgentPM CLI
**0.1.43+** on PATH (or configured through `AGENTPM`). The generated Node app loads `.env.local` and preserves values already set in the terminal.

## What It Demonstrates

- A Node SDK Harness host with one focused EmbeddingProvider implementation
- OpenAI `text-embedding-3-small` query embedding for a published AgentPM Knowledge package
- `knowledge.embedding_matches` alignment across provider, model, dimensions, and normalized vector metadata
- A normal Harness run where Knowledge retrieval can feed a multi-phase Loop
- Safe credential handling through `.env.local`, not `agentpm.harness.json`

## Generate Locally

From the repository root, after React Loop 0.1.1 has been published:

```bash
agentpm new ./template-packages/harness-embedding-provider/agent.json /tmp/harness-embedding-provider-check
cd /tmp/harness-embedding-provider-check
cp .env.local.example .env.local
pnpm install
pnpm dev -- --preflight-only
```

Set `OPENAI_API_KEY` in `.env.local` before the full run.

## Publish Checks

```bash
agentpm lint
agentpm publish --dry-run
```

The source for this Template package can be found [here](https://github.com/agentpm-dev/agentpm-examples/tree/main/template-packages/harness-embedding-provider).
