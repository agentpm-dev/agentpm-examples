# research-brief-playbook

`research-brief-playbook` is a publishable AgentPM Skill package for structured research workflows.

This Skill declares APDS **agentpm / 1.0.0**. Its exact research Tool
dependencies are:

- `@zack/web-page-extract@0.1.4`
- `@zack/robots-aware-crawl@0.1.3`
- `@zack/document-convert@0.1.1`
- `@zack/table-extract@0.1.1`
- `@zack/markdown-chunk@0.1.2`
- `@zack/summarize-text@0.1.12`

This package is intentionally a multi-tool Skill. The point is to show that a Skill can capture a repeatable workflow across several tools without turning into a separate app runtime.

Installing it resolves these dependencies; it does not crawl sources or execute
the procedure. Summarizing calls OpenAI and requires `OPENAI_API_KEY`, with
provider usage charges. The summarization Tool defaults to `gpt-6-luna`;
its optional `OPENAI_MODEL` override selects a model supporting `reasoning_effort: "none"`. The fetch/crawl helpers make network requests only when
explicitly invoked. Use a consumer that supports the required Tool interfaces;
the declared compatibility hints are not a runtime-readiness check.

## Files

- [SKILL.md](SKILL.md): the actual research workflow
- [references/research-brief-template.md](references/research-brief-template.md): default output structure
- [references/source-quality-checks.md](references/source-quality-checks.md): source and evidence rules
- [references/tool-selection-guide.md](references/tool-selection-guide.md): when to choose each tool in the stack
- [scripts/fetch-page.sh](scripts/fetch-page.sh): thin helper around `web-page-extract`
- [scripts/crawl-site.sh](scripts/crawl-site.sh): thin helper around `robots-aware-crawl`
- [scripts/summarize-brief.sh](scripts/summarize-brief.sh): thin helper around `summarize-text`

Each helper accepts:

- an inline JSON payload
- `--input-file <path>`
- or no args to fall through to plain `agentpm run`

## Local development

From this directory:

```bash
agentpm lint --strict
agentpm lint --strict --scope packaged --package-root .
agentpm package --strict --machine
```

Use AgentPM CLI **0.1.47 or a later compatible version** for these checks.
The helpers use unversioned Tool identities so the consumer's lock selects the
exact installed versions; keep that lock rather than replacing digests by hand.

After publication, install the exact Skill in a consumer workspace:

```bash
agentpm install @zack/research-brief-playbook@0.1.2
```

Bind the Skill in an Agent Package or explicitly follow its manual with the
installed Tools. `agentpm run` executes an individual Tool, not this Skill.

For an authorized maintainer, publish the prepared new version from this
directory after reviewing the changes and validation results:

```bash
agentpm publish --namespace zack --strict --sign
```

That command requires Registry credentials and an unlocked, trusted namespace
author key. It is not part of local validation and must not replace an existing
release. Source/README updates alone do not install or activate the Skill.

The source for this Skill package can be found [here](https://github.com/agentpm-dev/agentpm-examples/tree/main/skill-packages/research-brief-playbook).
