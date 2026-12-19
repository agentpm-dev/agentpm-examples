# triage-worker-python

`triage-worker-python` is a published AgentPM workflow template for bootstrapping a Python SDK triage worker project.

It generates a local project that:

- installs the published `@zack/ops-console` agent package through AgentPM
- installs one extra direct tool through the generated root `agent.json`
- loads the published agent with the AgentPM Python SDK
- reads that agent's direct `resolvedTools`, then loads the published Skills from `resolvedSkills` and each Skill's `resolvedTools` at runtime
- separately loads the extra direct tool from the generated local manifest

## SDK compatibility update

Version **0.1.6** generates apps with SDK **0.1.17+** and requires AgentPM CLI
**0.1.43+** on PATH (or configured through `AGENTPM`). This release preserves the SDK interfaces and updates the declared package dependencies.

## Runtime story

The intended flow for this template is:

- first run:
  - start with the local incidents fixture included in the scaffold
  - prove the worker can do useful triage without GitHub or Slack credentials (a configured model and `OPENAI_API_KEY` are still required)
- second step:
  - add `GITHUB_TOKEN` and optionally `SLACK_BOT_TOKEN`
  - let the same worker compare the local incident picture to live GitHub issues or draft Slack-ready updates

So the generated app does not switch between hard-coded modes. It always loads the same installed tools and lets the prompt determine whether the user wants:

- local fixture-first triage
- GitHub-enhanced triage
- or a Slack-ready draft/update flow

## Generated project shape

The scaffold includes:

- `README.md`
- `.env.example`
- `pyproject.toml`
- `app/`
- `fixtures/incidents.csv`
- `tests/test_scaffold.py`

The generated root `agent.json` is synthesized by `agentpm new`, and the generated `agentpm.workspace.json` records the published agent package root.

## Variables

This template currently uses:

- `project_name`
- `worker_label`
- `team_name`
- `input_path`

## Dependency model

This template intentionally demonstrates both dependency paths:

- published agent root:
  - `@zack/ops-console@0.1.7`
- extra direct tool:
  - `@zack/summarize-text@0.1.11`

That means the published agent package still matters here:

- it brings in direct operational tools like CSV and JSON-transform through `resolvedTools`
- it also brings in incident handoff, Slack update, and issue triage Skills through `resolvedSkills`
- those Skills then bring in GitHub and Slack-related capabilities through their resolved tools
- the extra direct tool shows how a generated app can also keep one local manifest-owned dependency alongside that published agent root

## Local development

From this template package directory:

```bash
agentpm lint
```

To verify the scaffold locally before publish:

```bash
agentpm new . ../triage-worker-python-test --var worker_label="Local Triage Worker"
```

After publish, generate a test project with:

```bash
agentpm new @zack/triage-worker-python@0.1.6 my-triage-app --var worker_label="Local Triage Worker"
```

## Release dependency pins

- `@zack/summarize-text@0.1.11`
- `@zack/ops-console@0.1.7`

These are the exact published package versions requested by this Template.
`agentpm new` installs dependencies and records the resolved workspace; it does
not execute the suggested commands or configure provider credentials.

This Template declares APDS `agentpm / 1.0.0`. Generated root and packaged local
Agent definitions retain their own identities; scaffolding does not make them
Runner-ready. Existing generated projects are updated separately.

## Tool credential availability

The generated app skips Tools that the SDK reports as missing required environment variables, so local-only tasks do not require Slack or GitHub credentials. The startup message identifies unavailable Tools; configure the required variable and restart when you need that integration.
