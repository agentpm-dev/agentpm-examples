# agentpm-examples

> **Note:** The code in this repository is **not production-ready**; it’s for demonstration and learning. You can install and test the tools via AgentPM, but don’t rely on them in production.

---

## AgentPM™ Examples Repository

### What is this?

A collection of AgentPM-maintained examples demonstrating how to build, publish,
install and use Agent Packages, reusable Components and project Templates.

The examples range from standalone Tools and Components to complete Agent Packages,
SDK integrations, Harness-hosted applications and automated publishing workflows.

[Browse working examples in the AgentPM documentation](https://agentpackagemanager.com/docs/latest/examples)
to find maintained source projects by goal, requirements and use case.

The source repository is organized into publishable package sources and consumer
workspaces:

- `agent-packages/*` contains the source for publishable Agent Packages
- `knowledge-packages/*` contains Knowledge package sources
- `loop-packages/*` contains Loop package sources
- `memory-packages/*` contains Memory Blueprint package sources
- `profile-packages/*` contains Instruction Profile package sources
- `skill-packages/*` contains Skill package sources
- `tools-node/*` and `tools-python/*` contain Tool package sources
- `template-packages/*` contains project Template package sources
- `agent-app-*` and `app-*` contain editable consumer workspaces demonstrating SDK,
  CLI, MCP and Harness integrations, including workspaces generated from published Templates

Each tool is intentionally simple to highlight integration, not performance.

### SDK prerequisites

Use the latest compatible AgentPM CLI and SDK releases. The SDK consumers in
this repository require Python `agentpm>=0.1.17` or Node `@agentpm/sdk@^0.1.17`.
The current locks containing APDS provenance fields require AgentPM CLI
**0.1.47 or newer** on PATH (or set `AGENTPM` to the CLI executable). All SDK
Tool calls use the CLI, including legacy Python and Node Tools. Containers and
CI runners must install the CLI.
After updating an existing checkout, run `uv sync --upgrade-package agentpm`
or `pnpm install` in the app to refresh its dependencies; installing a newer
CLI does not upgrade an older SDK environment.

For the published-SDK checks, use the no-model smoke entrypoints in
[Python devwork](agent-app-devwork-python/README.md#sdk-smoke-without-a-model-request)
and [Node research](agent-app-research-node/README.md#calling-a-managed-python-tool-from-node).
They exercise the published Agent's v4 lock and dependency-bearing summarizer
through the SDK, with an empty model key and no paid model request.

### Contents

- **Tools**
  - [`tools-node/web-page-extract`](tools-node/web-page-extract/)
  - [`tools-node/wikipedia-scrape`](tools-node/wikipedia-scrape/)
  - [`tools-node/github-issues`](tools-node/github-issues/)
  - [`tools-node/robots-aware-crawl`](tools-node/robots-aware-crawl/)
  - [`tools-node/slack-post-message`](tools-node/slack-post-message/)
  - [`tools-node/translate-text`](tools-node/translate-text/)
  - [`tools-node/resize-image`](tools-node/resize-image)
  - [`tools-python/document-convert`](tools-python/document-convert/)
  - [`tools-python/summarize-text`](tools-python/summarize-text/)
  - [`tools-python/markdown-chunk`](tools-python/markdown-chunk/)
  - [`tools-python/sentiment-analysis`](tools-python/sentiment-analysis/)
  - [`tools-python/csv-query`](tools-python/csv-query/)
  - [`tools-python/validate-order`](tools-python/validate-order/): Pydantic validation with managed Python dependency installation
  - [`tools-python/json-transform`](tools-python/json-transform/)
  - [`tools-python/table-extract`](tools-python/table-extract/)
- **Agents**
  - [`agent-app-research-node`](agent-app-research-node/)
  - [`agent-app-ops-python`](agent-app-ops-python/)
  - [`app-harness-minimal-agent`](app-harness-minimal-agent/)
  - [`app-harness-sdk-host-node`](app-harness-sdk-host-node/)
  - [`app-harness-sdk-host-python`](app-harness-sdk-host-python/)
  - [`app-harness-embedding-provider`](app-harness-embedding-provider/)
  - [`app-harness-provider-lab`](app-harness-provider-lab/)
  - [`app-harness-mcp-bridge`](app-harness-mcp-bridge/)
  - [`agent-app-support-assistant-workspace`](agent-app-support-assistant-workspace/)
  - [`agent-app-devwork-python`](agent-app-devwork-python/)
  - [`app-cli-automation-worker`](app-cli-automation-worker/)
  - [`app-mcp-tool-server`](app-mcp-tool-server/)
  - [`agent-app-python`](agent-app-python/)
  - [`agent-app-node`](agent-app-node/)

- **Agent packages**
  - [`agent-packages/research-node`](agent-packages/research-node/)
  - [`agent-packages/ops-python`](agent-packages/ops-python/)
  - [`agent-packages/devwork-python`](agent-packages/devwork-python/)

- **Knowledge packages**
  - [`knowledge-packages/support-response-handbook`](knowledge-packages/support-response-handbook/)
  - [`knowledge-packages/devwork-maintainer-guide`](knowledge-packages/devwork-maintainer-guide/)
  - [`knowledge-packages/agentpm-docs`](knowledge-packages/agentpm-docs/) — a multi-source AgentPM reference corpus with source provenance and retrieval checks.
  - [`knowledge-packages/m13-reference-corpus`](knowledge-packages/m13-reference-corpus/)
  - [`knowledge-packages/m13-reference-providers`](knowledge-packages/m13-reference-providers/)

- **Loop packages**
  - [`loop-packages/react-loop`](loop-packages/react-loop/)
  - [`loop-packages/support-escalation-loop`](loop-packages/support-escalation-loop/)
  - [`loop-packages/incident-response-loop`](loop-packages/incident-response-loop/)
  - [`loop-packages/devwork-triage-loop`](loop-packages/devwork-triage-loop/)

- **Memory packages**
  - [`memory-packages/support-customer-state`](memory-packages/support-customer-state/)
  - [`memory-packages/conversation-continuity`](memory-packages/conversation-continuity/)
  - [`memory-packages/devwork-maintainer-state`](memory-packages/devwork-maintainer-state/)

- **Profile packages**
  - [`profile-packages/support-response-style`](profile-packages/support-response-style/)
  - [`profile-packages/incident-operator-style`](profile-packages/incident-operator-style/)
  - [`profile-packages/devwork-maintainer-style`](profile-packages/devwork-maintainer-style/)

- **Skill packages**
  - [`skill-packages/incident-handoff-checklist`](skill-packages/incident-handoff-checklist/)
  - [`skill-packages/slack-status-update`](skill-packages/slack-status-update/)
  - [`skill-packages/issue-triage-playbook`](skill-packages/issue-triage-playbook/)
  - [`skill-packages/research-brief-playbook`](skill-packages/research-brief-playbook/)

- **Workflow templates**
  - [`template-packages/harness-minimal-agent`](template-packages/harness-minimal-agent/)
  - [`template-packages/harness-sdk-host-node`](template-packages/harness-sdk-host-node/)
  - [`template-packages/harness-sdk-host-python`](template-packages/harness-sdk-host-python/)
  - [`template-packages/harness-embedding-provider`](template-packages/harness-embedding-provider/)
  - [`template-packages/harness-provider-lab`](template-packages/harness-provider-lab/)
  - [`template-packages/harness-mcp-bridge`](template-packages/harness-mcp-bridge/)
  - [`template-packages/research-assistant-node`](template-packages/research-assistant-node/)
  - [`template-packages/triage-worker-python`](template-packages/triage-worker-python/)
  - [`template-packages/cli-automation-worker`](template-packages/cli-automation-worker/)
  - [`template-packages/mcp-tool-server`](template-packages/mcp-tool-server/)
  - [`template-packages/support-assistant-workspace`](template-packages/support-assistant-workspace/)

- **Skill workflow example**
  - [`skill-workflow-slack-post-message`](skill-workflow-slack-post-message/)

### Current agent patterns

The current recommended agent examples in this repo are:

- `agent-app-research-node`
  - Manual OpenAI tool calling loop
  - Generated from the published `@zack/research-assistant-node` workflow template
  - Best for learning the core mechanics of tool-calling agents in a generated local app
- `agent-app-ops-python`
  - LangChain-managed tools agent
  - Generated from the published `@zack/triage-worker-python` workflow template
  - Best for showing a Python template-generated app that mixes a published agent root with one direct local-manifest tool
- `agent-app-support-assistant-workspace`
  - Multi-manifest Python workspace
  - Generated from the published `@zack/support-assistant-workspace` workflow template
  - Best for showing the real AgentPM workspace shape with one published agent root plus local generated `agents/*.agent.json`
- `agent-app-devwork-python`
  - LangGraph workflow with explicit approval gating
  - Consumes the published `@zack/devwork-copilot` agent package
  - Best for showing stateful workflows and safe write actions
- `app-harness-minimal-agent`
  - Minimal `agentpm harness` workspace
  - Generated from the `@zack/harness-minimal-agent` workflow template; this checked-in workspace now selects the verified `@zack/devwork-copilot@0.1.12` release
  - Best for learning the shortest Harness path: install one Agent package, check preflight, open the TUI, or run one headless prompt with a report
- `app-harness-sdk-host-node`
  - Node SDK-hosted Harness workspace
  - Generated from the `@zack/harness-sdk-host-node` workflow template
  - Best for learning how a Node app hosts the model provider, Hooks, approvals, events, and report access while Harness owns Loop execution
- `app-harness-sdk-host-python`
  - Python SDK-hosted Harness workspace
  - Generated from the `@zack/harness-sdk-host-python` workflow template
  - Best for learning the same hosted Harness pattern from Python
- `app-cli-automation-worker`
  - Shell-first `agentpm run` workflow
  - Generated from the published `@zack/cli-automation-worker` workflow template
  - Best for showing file-based CLI automation without writing SDK code
- `app-mcp-tool-server`
  - Local HTTP MCP server
  - Generated from the published `@zack/mcp-tool-server` workflow template
  - Best for showing how AgentPM can expose a curated pinned tool set over MCP without extra app code

The older `agent-app-node` and `agent-app-python` directories are still present as earlier examples, but the apps above are the clearest current patterns.

### Example groups

Some examples in this repo focus on core reusable building blocks:

- `web-page-extract`: fetch and normalize a page into metadata, links, and cleaned content
- `markdown-chunk`: split text into deterministic chunks with heading context
- `csv-query`: filter, sort, group, and aggregate CSV data
- `json-transform`: apply reusable transformations to JSON objects and arrays

Some focus on external system integrations:

- `github-issues`: list, create, comment on, and update GitHub issues
- `slack-post-message`: post or update Slack messages for notifications and agent status updates

And some focus on retrieval and document-heavy workflows:

- `robots-aware-crawl`: bounded multi-page crawling with robots.txt awareness
- `document-convert`: normalize local documents into markdown or text
- `table-extract`: turn HTML or CSV tables into structured rows and columns

The new Skill packages sit one level above those tools:

- `incident-handoff-checklist`: procedural-only operational continuity
- `slack-status-update`: how to turn findings into concise Slack communication
- `issue-triage-playbook`: how to inspect a GitHub queue and recommend follow-through
- `research-brief-playbook`: how to move from collected evidence to a usable research brief

### Interoperability surfaces

AgentPM tools in this repo can be used through several different surfaces:

- SDK loading inside agent apps with the Node and Python SDKs
- shell execution with `agentpm run`
- local MCP exposure with `agentpm serve --mcp`
- starter Skill scaffolds with `agentpm export --skill`

Example flow using the published `@zack/slack-post-message` tool:

```bash
agentpm install @zack/slack-post-message
agentpm run @zack/slack-post-message --input '{"action":"post_message","channel":"C123456","text":"hello from AgentPM"}'
agentpm serve --mcp --tool @zack/slack-post-message
agentpm export --skill @zack/slack-post-message
```

That is the main interoperability idea behind this repo:

- package once with AgentPM
- install and run through AgentPM
- expose the same packaged artifact to MCP clients or Skill-based workflows when needed

### Install workflows shown in this repo

This repo currently demonstrates:

- **direct package install for agent apps**
  - `agentpm install @namespace/agent-name@version`
  - the published agent lands in `.agentpm/agents/...`
  - resolved tools land in `.agentpm/tools/...`
  - the app loads the installed agent with the SDK and then loads its resolved tools

- **template-generated app bootstrap**
  - `agentpm new @namespace/template-name target-dir`
  - the generated app receives a root `agent.json`, `agent.lock`, `agentpm.workspace.json`, and `.agentpm/template.json`
  - the app then loads the installed tools declared in the generated local manifest

- **Harness template-generated workspace**
  - `agentpm new @namespace/harness-minimal-agent target-dir`
  - the generated workspace receives Harness config files and a consumer-context file
  - `agentpm harness --json` checks preflight readiness
  - `agentpm harness` opens the interactive TUI
  - `agentpm harness --headless --report reports/run.json --input "..."` runs the same Agent from scripts or CI

- **Harness SDK-hosted apps**
  - `agentpm new @namespace/harness-sdk-host-node target-dir`
  - `agentpm new @namespace/harness-sdk-host-python target-dir`
  - the generated app starts `agentpm harness --machine` from the SDK
  - the app hosts the model provider, Hooks, approval controller, cancellation behavior, event stream, and report handling

- **manifest/package authoring**
  - `agent-packages/*` contains the source manifests used to publish the example agents
  - `template-packages/*` contains the source manifests used to publish official workflow templates
  - tool examples continue to show direct manifest authoring and publishing with `agent.json`

### Quick workspace setup

```bash
# from repo root
pnpm -r install                    # installs Node deps for node tools & node apps
uv sync --directory agent-app-python
uv sync --directory agent-app-ops-python
uv sync --directory agent-app-devwork-python
uv sync --directory tools-python/summarize-text
uv sync --directory tools-python/sentiment-analysis
```

> Env files: for SDKs needing keys, use `.env.local` in the corresponding package (see each README).

---

### Portability & dependencies (Python managed dependencies, JS bundling)

#### Python (managed dependencies)

New Python Tool versions declare requirements in `agent.json` under
`runtime.dependencies`. AgentPM installs hash-verified locked wheels into a
managed environment for the Tool, separate from the consumer application's
Python environment. Vendored dependencies are a legacy or manual strategy,
not the recommended default for new Python Tools. See
[Python Tool authoring and migration](#python-tool-authoring-and-migration) below
for release and portability details.

#### JavaScript/Node (bundling)

Node example tools prefer bundling so the runtime artifact is a small, explicit `dist/` payload rather than a source tree plus a larger dependency install story.

The point here is the same: publish the thing you actually want executed. That keeps installation simpler and makes the packaged tool easier to reason about.

### Running the core building block tests

Run these and the following test commands from the repository root after
installing the prerequisites described in each example's README. Each command
runs in a subshell so it leaves the working directory unchanged.

```bash
(cd tools-node/web-page-extract && npm test)
(cd tools-python/markdown-chunk && python -m unittest discover -s tests -p 'test_*.py')
(cd tools-python/csv-query && uv run --python 3.11 python -m unittest discover -s tests -p 'test_*.py')
(cd tools-python/json-transform && uv run --python 3.11 python -m unittest discover -s tests -p 'test_*.py')
```

### Running the integration tool tests

```bash
(cd tools-node/github-issues && npm test)
(cd tools-node/slack-post-message && pnpm test)
```

### Running the retrieval and document tests

```bash
(cd tools-node/robots-aware-crawl && npm test)
(cd tools-python/document-convert && python -m unittest discover -s tests -p 'test_*.py')
(cd tools-python/table-extract && python -m unittest discover -s tests -p 'test_*.py')
```

### Running the current agent apps

Choose the appropriate command from the repository root and run it separately.
Follow the example's README for setup, model or service credentials and
permissions. Commands that copy `.env.example` are for a fresh workspace; do not
overwrite an existing configured `.env.local`.

```bash
(cd agent-app-research-node && pnpm dev)
(cd agent-app-ops-python && agentpm install && uv sync && uv run python -m dotenv -f .env.local run -- python -m app.main)
(cd agent-app-support-assistant-workspace && cp .env.example .env.local && agentpm install && uv sync && uv run python app/main.py)
(cd agent-app-devwork-python && agentpm install @zack/devwork-copilot@0.1.12 && uv run python -m dotenv -f .env.local run -- python -m app.main)
(cd app-cli-automation-worker && cp .env.example .env.local && agentpm install && bash scripts/run-daily-brief.sh)
(cd app-mcp-tool-server && cp .env.example .env.local && agentpm install && set -a && source .env.local && set +a && agentpm serve --mcp)
```

## Automated publication

See [publishing from GitHub Actions](publishing/README.md) for package-specific release tags,
encrypted signing keys and clean-consumer verification.

## Python Tool authoring and migration

For new Python Tool versions, declare requirements in `agent.json` under
`runtime.dependencies`, prepare/review `agent.lock` with
`agentpm publish --dry-run --refresh-python`, and publish with an explicit
namespace. The Tool payload is separate from the hash-verified wheels installed
in the consumer's managed environment. `_vendor` is a legacy/manual strategy;
copying native distributions from one workstation can break other targets.
Existing published versions remain valid and do not require a forced republish.

A new Python release has one immutable target inventory: portable source can
use one `any` artifact even with native dependencies; genuinely native payloads
need native runner builds. Read the [Python dependency reference](https://agentpackagemanager.com/docs/latest/reference/python-dependencies),
[release integrity reference](https://agentpackagemanager.com/docs/latest/reference/release-integrity)
and [CI workflow instructions](publishing/README.md).

Consumer apps (`agent-app-*`) demonstrate package use and are not published Agent
packages. Update their AgentPM dependencies through `agentpm install`; refresh
language SDK dependencies through uv/pnpm. Do not hand-edit installed state or
consumer locks to simulate an update. Templates publish their own versions and
generate editable app source; republishing a template does not update an existing
app automatically.

### Declared Template release updates

The seven Templates below declare APDS `agentpm / 1.0.0` and request the repaired
published Component/Agent versions. All seven Template versions are now published and verified, including support
`0.1.9` with the repaired `sentiment-analysis@0.1.6` dependency. Previously generated apps keep their
existing versions until updated independently.

- `@zack/cli-automation-worker@0.1.2`
- `@zack/harness-minimal-agent@0.1.3`
- `@zack/harness-provider-lab@0.1.2`
- `@zack/mcp-tool-server@0.1.1`
- `@zack/research-assistant-node@0.1.2`
- `@zack/support-assistant-workspace@0.1.9`
- `@zack/triage-worker-python@0.1.4`

Generation does not execute authored entrypoints. Follow each generated README
for SDK/runtime dependencies, model credentials and preflight requirements.

The published `sentiment-analysis@0.1.6` repairs the support Template’s nested
Tool packaging, declares its VADER runtime dependency and uses normal Python
module execution. Its actual artifact, Registry results, trusted install and
module runs are verified. Support’s source now selects that exact Tool version.

The ten selected consumer workspaces now use the verified published releases.
Their locks were produced by actual `agentpm install`, with signature and
attestation checks and byte-identical frozen replay. Existing app orchestration
is preserved; `agent-app-node` and `agent-app-python` remain legacy examples.
Native tests, Node builds/typechecks, SDK loading, local MCP discovery and the
CLI worker pipeline were checked without live model or SaaS calls. Running
model-backed workflows still requires the documented credentials and runtime
configuration. These consumer updates require no Registry publication.

## Contributing and support

Shared community guidance: [Contributing](https://github.com/agentpm-dev/.github/blob/main/CONTRIBUTING.md) · [Security reporting](https://github.com/agentpm-dev/.github/blob/main/SECURITY.md) · [Support](https://github.com/agentpm-dev/.github/blob/main/SUPPORT.md).

## License

[MIT](LICENSE) for AgentPM-owned repository source. Existing separate license notices apply to their respective materials.
