# harness-minimal-agent

`harness-minimal-agent` is the smallest Harness starter in this template family.

It generates a workspace that installs one published Agent package, `@zack/devwork-copilot@0.1.11`, and runs that Agent through `agentpm harness`.

## What gets generated

The scaffold includes:

- `README.md`
- `.gitignore`
- `.env.local.example`
- `agentpm.harness.json`
- `agentpm.ollama.harness.json`
- `maintainer-context.md`
- `reports/.gitkeep`
- `tests/test_scaffold.py`

`agentpm new` also synthesizes the generated root `agent.json`, `agent.lock`, and `agentpm.workspace.json`.

## Dependency model

This template has one direct Template dependency:

- `@zack/devwork-copilot@0.1.11`

That Agent package pulls in the rest of the package graph:

- Loop: `@zack/devwork-triage-loop@0.1.1`
- Skill: `@zack/issue-triage-playbook@0.1.1`
- Tool through the Skill: `@zack/github-issues@0.1.2`
- Knowledge: `@zack/devwork-maintainer-guide@0.1.1`
- Memory: `@zack/devwork-maintainer-state@0.1.1`
- Profile: `@zack/devwork-maintainer-style@0.1.1`

The Agent also declares the direct Tool `@zack/summarize-text@0.1.11`. It is model-backed and requires `OPENAI_API_KEY` when invoked.

## Local development

From this template package directory:

```bash
agentpm lint
```

To verify file rendering locally before publish:

```bash
agentpm new . ../../harness-minimal-agent-test
```

After this Template version is published:

```bash
agentpm new @zack/harness-minimal-agent@0.1.2 my-harness-agent
cd my-harness-agent
agentpm harness --json
```

## Release dependency pins

- `@zack/devwork-copilot@0.1.11`

These are the exact published package versions requested by this Template.
`agentpm new` installs dependencies and records the resolved workspace; it does
not execute the suggested commands or configure provider credentials.

This Template declares APDS `agentpm / 1.0.0`. Generated root and packaged local
Agent definitions retain their own identities; scaffolding does not make them
Runner-ready. Existing generated projects are updated separately.

The supplied model configs preserve the existing consumer context and scopes.
The installed Agent also needs a compatible runtime for its illustrative
4-dimensional Knowledge corpus. Run preflight before attempting a Run; merely
setting a model key does not satisfy that Knowledge requirement.
