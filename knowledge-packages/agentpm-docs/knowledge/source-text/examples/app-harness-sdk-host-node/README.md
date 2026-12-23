# app-harness-sdk-host-node

Harness SDK Host Node is a Node SDK host example for AgentPM Harness.

The app launches `agentpm harness --machine`, registers host services from TypeScript, runs the published `@zack/react-loop` Loop, approves its authored checkpoint, and prints the report summary and trace path at the end.

This checked-in app was generated from the published `harness-sdk-host-node` workflow template and then kept in this repo as the canonical Node SDK-hosted Harness example. To create your own copy, run `agentpm new @zack/harness-sdk-host-node <target-dir>` instead of copying this directory.

Template source:

- [`template-packages/harness-sdk-host-node`](https://github.com/agentpm-dev/agentpm-examples/blob/693f813eabebf208677e7b36e74a08a0e4cca36e/template-packages/harness-sdk-host-node)

## SDK and CLI prerequisites

Use the latest compatible AgentPM CLI and SDK releases. This workspace's current
lock contains APDS provenance fields and requires AgentPM CLI **0.1.47 or newer**;
use AgentPM SDK **0.1.17 or newer**. Install the CLI on PATH (or set `AGENTPM`
to its executable). Every SDK Tool call delegates to the CLI, including legacy
Python and Node Tools. Install the CLI in container images and CI jobs that run
this app.

## Package shape

This template does not install a published Agent package. `agentpm new` creates the root `agent.json` locally in the generated workspace, and that local Agent depends on the published `@zack/react-loop@0.1.1` Loop.

The bindings in `agentpm.harness.json` are runtime-service bindings:

- `node-host-model` is hosted by this Node app
- `sdk-before-model` is the Hook implementation registered by this Node app
- the approval controller is hosted by this Node app

That is the intended SDK-host shape: local Agent, published Loop, app-hosted Harness services.

## What this workspace shows

- `HarnessClient` driving `agentpm harness --machine`
- a Node-hosted ModelRuntime named `node-host-model`
- a `before_model_request` Hook implemented in the app
- a host approval controller for the `approve-next-action` checkpoint in `@zack/react-loop`
- SDK-supplied trusted scope override through `scopes`
- event streaming, usage, report access, and deterministic shutdown
- Ctrl+C cancellation through `cancelRun()`

## Setup

From this checked-in app directory, install its declared AgentPM dependencies first. This restores the packages referenced by `agent.lock`; copying or cloning source does not include installed state. A new project created with `agentpm new` already performs this dependency installation.

```bash
agentpm install
```

```bash
cp .env.local.example .env.local
pnpm install
```

If you set variables in `.env.local`, the app loads them automatically with `dotenv`.

Useful optional values:

- `AGENTPM=/path/to/agentpm` to run a locally built CLI
- `SDK_HOST_USER=node-sdk-user` to change the user scope sent by the SDK host

## First run

```bash
pnpm dev -- "Use this SDK-hosted Harness example to inspect the generated workspace."
```

The run should finish without external model credentials because the model provider is implemented in `src/main.ts`.

## If it does not run

Start with Harness preflight:

```bash
pnpm dev -- --preflight-only
```

This check goes through the SDK host path, so host model, Hook, and approval services are registered before preflight. If the SDK app cannot find the CLI, set `AGENTPM` in `.env.local`.

## What to inspect

- `src/main.ts` for the hosted model, Hook, approval callback, cancellation handler, and event printing
- `agentpm.harness.json` for the host model/provider/Hook/approval configuration
- `agent.lock` for the installed `@zack/react-loop` dependency
- `reports/` after you add your own `--report` usage or extend the app

## Common next additions

- Add an AgentPM Tool to the local Agent by editing `agent.json`, then run `agentpm install`. To make a Tool available only in one phase, update the Loop package or choose a Loop whose phase access rules expose that Tool only where it should be available.
- Replace the deterministic model provider with a real internal model gateway.
- Add hosted Knowledge, Memory, or embedding providers using the same SDK registration pattern.
- Expand the Hook to inject policy context or reject requests before a provider call.
- Add a second command that runs headless as part of a larger script or CI task.
- Change `trace.content` from `redacted` to `full` only for local debugging; secret-keyed values are still redacted, but full traces can contain more operational detail.

The TUI requires a real interactive terminal. In CI, prefer this SDK machine app or `agentpm harness --headless`.

## Tests

```bash
pnpm test
```
