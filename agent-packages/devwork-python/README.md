# devwork-copilot

[![@zack/devwork-copilot - Agent Package Card](https://agentpackagemanager.com/packages/3199cd1c-dfe1-4f08-92a9-fdebef838c86/latest/card.png)](https://agentpackagemanager.com/agents/3199cd1c-dfe1-4f08-92a9-fdebef838c86/vlatest/overview)

`devwork-copilot` is an Agent Package for maintainer and repository review workflows. Version **0.1.12** declares APDS **agentpm / 1.0.0** and pins the following Components:

| Component                        | Exact version | Purpose                                                    |
| -------------------------------- | ------------- | ---------------------------------------------------------- |
| `@zack/summarize-text`           | `0.1.12`      | Condense supplied issue text and maintainer notes          |
| `@zack/issue-triage-playbook`    | `0.1.1`       | Issue triage procedure; inherits `github-issues@0.1.2`     |
| `@zack/devwork-maintainer-guide` | `0.1.1`       | Maintainer guidance with illustrative retrieval vectors    |
| `@zack/devwork-maintainer-state` | `0.1.1`       | Maintainer preferences, active threads and follow-up notes |
| `@zack/devwork-maintainer-style` | `0.1.1`       | Authored communication guidance and approval boundaries    |
| `@zack/devwork-triage-loop`      | `0.1.1`       | Inspect, draft and resolve/handoff, including revision     |

The authored bindings make the summarizer available during `inspect-issue` and `draft-comment`; `resolve-or-handoff` disables Tools. The Profile and selected Memory operations apply globally, while Tool, Skill, Knowledge and Memory-space bindings are phase-scoped. `maintainer-context.md` is supplied by the consuming workspace, not bundled private repository context or a capability grant.

The definition describes composition and workflow. Installation does not configure a retrieval service, store live Memory records, authorize GitHub writes or establish Runner readiness. Use a compatible configured Runner; authored approval boundaries still require runtime support and authorization.

## Install and inspect

Use the current released AgentPM CLI (at least **0.1.46** for declared README/license authoring), Python **3.11+**, and Node **20+** for the inherited GitHub Tool. After this version is published, start from a consumer workspace:

```bash
mkdir devwork-check
cd devwork-check
agentpm init --name devwork-check
agentpm install @zack/devwork-copilot@0.1.12
agentpm install --frozen
```

Review the generated `agent.lock` and installed manifests. Keep `.agentpm/` caches and runtime state out of source control. Commit portable consumer state only after a real install; do not invent integrity values or edit installed dependency versions by hand.

## Supplied-text Harness check

Supply the consumer context and a model configuration in the same workspace. Replace the example scope values with your own:

```bash
cat > maintainer-context.md <<'EOF'
Review supplied maintainer notes. Do not fetch GitHub issues or perform write actions for this check. Hand off after producing the requested summary.
EOF
cat > agentpm.harness.json <<'EOF'
{
  "version": 1,
  "model": {"provider": "openai", "model": "gpt-6-luna", "options": {"reasoning_effort": "none"}},
  "scopes": {"user": "local-maintainer", "repository": "example/repository"},
  "runtime": {"state_dir": ".agentpm-state"},
  "trace": {"enabled": true, "level": "normal", "content": "redacted"}
}
EOF
export OPENAI_API_KEY='your-key'
agentpm harness @zack/devwork-copilot@0.1.12 --json
```

Preflight reports local readiness without starting a Run. Resolve any reported requirements before execution. The Knowledge package's example vectors and the Memory Blueprint alone do not provision compatible providers. The following direct Tool call and Harness Run use OpenAI and can incur charges:

```bash
agentpm run @zack/summarize-text@0.1.12 --input '{"text":"The maintainer reproduced the bug and requested a regression test before merging.","max_words":60}'
mkdir -p reports
agentpm harness @zack/devwork-copilot@0.1.12 --headless --input 'During inspection, call summarize-text on this supplied note with a 60-word budget: The maintainer reproduced the bug and requested a regression test before merging. Hand off when the summary is complete.' --report reports/summarizer-check.json
```

Confirm the report/trace contains an actual `summarize-text` call, rather than only a model-written summary. The supplied-text check may hand off after inspection without entering later phases. `GITHUB_TOKEN` is needed for live GitHub actions; it is not needed to summarize supplied text. This package is a candidate for a configurable first-run example; it is not a permanent starter selection or a measured cost/success guarantee.

## Develop and publish

[Source](https://github.com/agentpm-dev/agentpm-examples/tree/main/agent-packages/devwork-python) · [Python SDK consumer](../../agent-app-devwork-python/README.md) · [Harness workspace](../../app-harness-minimal-agent/README.md)

Consumer examples retain their own exact published pins until updated and tested separately. The dependencies in the table are already published. From this package directory, inspect and build the composition without making a model request:

```bash
agentpm lint --strict
agentpm lint --strict --apds packaged --package-root .
agentpm package --strict --machine --output /tmp/devwork-copilot-build
```

The maintainer publishes the prepared new version through the normal namespace/signing flow. Publishing packages the composition; it does not create a consumer lock or execute the Agent. Preserve every existing published version. [Optional GitHub publication workflows](../../publishing/README.md) remain a separate release method.
