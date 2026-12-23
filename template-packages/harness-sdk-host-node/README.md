# Harness SDK Host Node

Version **0.1.3** declares APDS **agentpm / 1.0.0**.

Publishable source for the `@zack/harness-sdk-host-node` workflow template.

This template generates a TypeScript app that launches `agentpm harness --machine` through the Node SDK, registers a host model provider, adds a before-model Hook, approves an authored Loop checkpoint, and prints the resulting report summary and trace location.

Generated apps use a local root `agent.json`. The template does not install a published Agent package; the local Agent depends on the published `@zack/react-loop@0.1.1` Loop, while `agentpm.harness.json` binds runtime services hosted by the Node app.

Before publishing:

```bash
agentpm lint
agentpm publish --dry-run
```

From the repository root, smoke the local Template after React Loop 0.1.1 has been published:

```bash
agentpm new ./template-packages/harness-sdk-host-node/agent.json /tmp/harness-sdk-host-node-check
cd /tmp/harness-sdk-host-node-check
cp .env.local.example .env.local
pnpm install
pnpm dev
```

## SDK compatibility update

Generated apps use SDK **0.1.17+** and require AgentPM CLI
**0.1.43+** on PATH (or configured through `AGENTPM`). The generated Node app loads `.env.local` and preserves values already set in the terminal.

The template advertises both its SDK host and `agentpm-harness` execution
surfaces so discovery matches the generated app's actual entrypoint.
