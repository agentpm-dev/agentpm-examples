# agent-app-devwork-python

Interactive local GitHub maintainer copilot built on the AgentPM Python SDK and an explicit LangGraph workflow.

## What it does

This app installs the published `devwork-copilot` agent package, loads it with the AgentPM Python SDK, and uses the direct tools and Skill-backed tools resolved for that agent inside a graph-driven devwork loop.

Published agent package:

- `@zack/devwork-copilot@0.1.11`, including `@zack/summarize-text@0.1.11`

Package source:

- [`agent-packages/devwork-python`](https://github.com/agentpm-dev/agentpm-examples/tree/main/agent-packages/devwork-python)

## Pattern

This example shows a real app that:

- installs a published agent package
- loads that agent with `load_agent(...)`
- reads direct `resolvedTools` from the agent
- reads `resolvedSkills`, loads those Skills with `load_skill(...)`, and then loads each Skill's `resolvedTools`
- reads `resolvedKnowledge`, loads the installed Knowledge package with `load_knowledge(...)`, and exposes the vector package metadata in the terminal banner
- reads `resolvedLoop`, loads the installed `@zack/devwork-triage-loop` Loop package, and exposes its entry phase, phase count, and transition count in the terminal banner
- reads `resolvedMemory`, loads the installed `@zack/devwork-maintainer-state` Memory Blueprint, and exposes its installed spaces, lifecycle operations, and contract summary in the terminal banner
- reads `resolvedProfiles`, loads the installed `@zack/devwork-maintainer-style` Instruction Profile, and exposes its role, objectives, constraints, and tone in the terminal banner
- reads the authored agent bindings from the published manifest and exposes their consumer-context, global, phase, and MCP surfaces in the terminal banner
- feeds the loaded Skill manual into the workflow prompt
- feeds the loaded Instruction Profile metadata into the workflow prompt
- runs a stateful maintainer workflow against real installed packages

- orchestration style: LangGraph state machine with guarded transitions
- runtime: Python
- best for: showing explicit workflow state, approval gates, and safer write-capable agent behavior

## Expected agent install

From this app directory, install the published agent package:

```bash
agentpm install @zack/devwork-copilot@0.1.11
```

That should install:

- the agent artifact under `.agentpm/agents/...`
- the resolved Knowledge artifact under `.agentpm/knowledge/...`
- the resolved Loop artifact under `.agentpm/loops/...`
- the resolved Memory artifact under `.agentpm/memory/...`
- the resolved Profile artifact under `.agentpm/profiles/...`
- the resolved Skill artifact under `.agentpm/skills/...`
- the resolved tool artifacts under `.agentpm/tools/...`
- the summarizer's managed Python environment under `.agentpm/runtimes/python/...`

Use the latest compatible AgentPM CLI and SDK releases. This workspace's current
lock contains APDS provenance fields and requires AgentPM CLI **0.1.47 or newer**.
Use Python **3.11 or newer**. The Tool's dependencies are provisioned by AgentPM
separately from this app's `uv` environment.

Python SDK **0.1.17+** reads this real v4 consumer lock and invokes all Tools
through `agentpm run --machine`, including the summarizer's managed environment.
It never rewrites the lock or installs dependencies during a Tool call. If
runtime state is missing, run `agentpm install` explicitly with the selected
Python; use `--refresh` for damaged packages. Older SDKs cannot run this lock.

## Setup

From this app directory:

```bash
uv sync
```

This example requires `agentpm>=0.1.17` so the Python SDK can load installed Knowledge, Loop, Memory, and Profile packages with `load_knowledge(...)`, `load_loop(...)`, `load_memory(...)`, and `load_profile(...)`.

## Environment

Create a local env file:

```bash
cp .env.example .env.local
```

Set:

- `OPENAI_API_KEY`
- optionally `OPENAI_MODEL`
- `GITHUB_TOKEN`

## Run

```bash
cd agent-app-devwork-python
uv run python -m dotenv -f .env.local run -- python -m app.main
```

## Run tests

```bash
cd agent-app-devwork-python
uv run python -m unittest discover -s tests -p 'test_*.py'
```

## REPL commands

- `/help`: show commands
- `/tools`: list loaded tools
- `/approve`: execute the currently pending GitHub write action
- `/cancel`: discard the currently pending GitHub write action
- `/reset`: clear conversation history and pending actions
- `/quit`: exit

## Example prompts

- `Use summarize-text to summarize this note in 50 words or fewer: The maintainer reproduced the bug and requested a regression test before merging.`
- `List the open issues in agentpm-dev/agentpm-examples and tell me which one should be handled first.`
- `Review open issues in agentpm-dev/agentpm-examples and draft a maintainer comment for the most recent one asking whether it is still reproducible.`
- `Look at issue #18 in agentpm-dev/agentpm-examples and propose a concise follow-up comment, but do not post it yet.`
- `Comment on issue #18 that it should be resolved now.`

For write requests, the app should stop and ask for `/approve` before executing the GitHub mutation.

For the supplied-text summarization check, confirm the banner shows Agent
`0.1.11` and Tool `summarize-text@0.1.11`, then look for an actual Tool call and
`[tool result]` output. This uses the OpenAI API; it does not require a GitHub request.

## Notes

- This app intentionally uses an explicit graph with state and guarded transitions so it contrasts with the other example orchestration styles.
- GitHub write actions are gated behind explicit user approval.
- The graph keeps local conversational state across turns until `/reset`.
- Tool calls and tool outputs are logged so the execution path is easy to inspect.
- The current published agent package brings in `issue-triage-playbook`, so the workflow prompt includes the packaged triage manual as part of its maintainer guidance.
- The current published agent package also brings in `devwork-maintainer-guide`, and the banner prints its installed vector-mode metadata so you can confirm the Knowledge dependency was resolved correctly.
- The current published agent package also brings in `devwork-triage-loop`, and the banner prints its installed Loop metadata so you can confirm the Loop dependency was resolved correctly.
- The current published agent package also brings in `devwork-maintainer-state`, and the banner prints its installed Memory Blueprint metadata so you can confirm the Memory dependency was resolved correctly.
- The current published agent package also brings in `devwork-maintainer-style`, and the banner prints its installed Instruction Profile metadata so you can confirm the Profile dependency was resolved correctly.
- The current published agent package also includes authored bindings, and the banner summarizes those bindings so you can see how the packaged agent scoped its context surfaces.

## SDK smoke without a model request

After installing `@zack/devwork-copilot@0.1.11` in this app or a clean consumer:

```bash
uv run python -m app.sdk_smoke /absolute/path/to/consumer
```

The smoke loads the installed Agent and Skill-transitive Tool references from
the real lock, then calls summarize-text through the SDK. It overrides the model
key with an empty value and expects the Tool's `INPUT_MISSING_API_KEY` result.
This imports the actual installed Python dependencies without making a model
request. The normal app still uses your credentials for real summarization.
No lock version or integrity value should be hand-edited.

## Updated AgentPM dependencies

This app uses the published package versions listed below. The
workspace is maintained in place, with its existing orchestration and
configuration preserved. Any generated-from description records its original
Template version; it is not a claim that custom app source was regenerated.

From this app directory, resolve the authored requests and install real artifacts:

```bash
agentpm install @zack/devwork-copilot@0.1.11 --require-signature --require-attestation
agentpm install @zack/devwork-copilot@0.1.11 --frozen --require-signature --require-attestation
```

Keep the selected `AGENTPM_PYTHON` consistent between installation and SDK/CLI
Tool calls. For example, when using the Python 3.11 uv setup, set it to the
absolute interpreter returned by `uv python find 3.11` before installing and
running Tools. App uv/pnpm dependencies remain separate from the AgentPM-managed
Tool runtime. Runtime caches and provider state stay out of source control.

This app deliberately has no local `agent.json`; the install command records the
published Agent root and real dependency graph in `agent.lock`.
