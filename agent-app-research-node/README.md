# agent-app-research-node

Interactive local research assistant built on the AgentPM Node SDK.

## What it does

This app was generated from the published `research-assistant-node` workflow template and then checked into this repo as the canonical Node SDK research example.

It loads the tools declared in the generated `agent.json`, then runs an interactive research workflow against real installed AgentPM packages.

Published template package:

- `@zack/research-assistant-node@0.1.0`

Template source:

- [`template-packages/research-assistant-node`](https://github.com/agentpm-dev/agentpm-examples/tree/main/template-packages/research-assistant-node)

## Pattern

This example shows a real app that:

- is generated with `agentpm new`
- installs one local Skill dependency plus one remaining direct tool through the generated `agent.json`
- loads the installed Skill with `loadSkill(...)`
- loads the Skill's resolved tools plus the remaining direct tool with `load(...)`
- feeds the Skill manual into the system prompt so the research procedure is packaged alongside the tool graph
- runs an interactive research workflow against real installed packages

- orchestration style: manual OpenAI tool-calling loop
- runtime: Node
- best for: learning the core tool-calling mechanics with a generated local app rather than a published agent package

It is a good fit if you want to:

- fetch and extract webpage content
- crawl a small public source set
- convert local documents into markdown or text
- summarize and translate results

## Setup

From the repo root:

```bash
pnpm install --filter agentpm-examples-agent-app-research-node
```

Or from this app directory:

```bash
pnpm install
```

## Environment

Install Node dependencies:

Create a local env file:

```bash
cp .env.example .env.local
```

Set:

- `OPENAI_API_KEY`
- optionally `OPENAI_MODEL` if you do not want the default `gpt-4o-mini`

## Run in dev mode

```bash
pnpm dev
```

## Build and run

```bash
pnpm build
pnpm start
```

## REPL commands

- `/help`: show commands
- `/tools`: list loaded tools
- `/reset`: clear conversation history
- `/quit`: exit

## Example prompts

- `Crawl https://docs.github.com up to 3 pages, identify the main themes, and summarize them in bullets.`
- `Extract the main content from https://docs.github.com and translate the summary to Spanish.`
- `Convert a local HTML or JSON file to markdown, then summarize the result.`
- `Extract the first table from a local HTML file and explain what it contains.`
- `Chunk a long markdown document into sections and summarize the most important points.`

## Notes

- This checked-in example was originally scaffolded with `agentpm new`.
- `agentpm new` already installed the declared tool dependencies and wrote `agent.lock`.
- The current local app manifest depends on `@zack/research-brief-playbook@0.1.1` plus a direct `@zack/translate-text` tool.
- If you later edit `agent.json`, rerun `agentpm install` to regenerate `agent.lock`.
- This app keeps conversational history across prompts until you run `/reset`.

## Calling a managed Python Tool from Node

Use the latest compatible Node SDK and AgentPM CLI releases. This workspace's
current lock contains APDS provenance fields and requires CLI **0.1.47+**; use
Node SDK **0.1.17+**. Every Tool call goes through `agentpm run --machine`;
CLI install provisions Python dependencies.
The app's normal Node Tool calls use the same bridge.

To verify this app’s installed research Skill and a Python Tool without a model
request, install the authored app dependencies and run:

```bash
cd agent-app-research-node
agentpm install --require-signature --require-attestation
pnpm sdk:smoke
```

The smoke reads the real v4 lock, verifies all six installed research Skill Tool refs,
and calls summarize-text through the SDK with an explicitly empty model key.
The expected Tool result is `INPUT_MISSING_API_KEY`; dependencies are imported
but no model request occurs. This does not alter this app's authored manifest
or invent lock integrity values. Reinstall explicitly if the managed runtime
is missing/stale; SDK calls never provision it.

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

- `@zack/research-brief-playbook@0.1.1`
- `@zack/translate-text@0.1.5`
