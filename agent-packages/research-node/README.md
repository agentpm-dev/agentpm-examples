# research-console

[![@zack/research-console - Agent Package Card](https://agentpackagemanager.com/packages/f5ce78b4-384e-4611-b6ed-ea599dafc85e/latest/card.png)](https://agentpackagemanager.com/agents/f5ce78b4-384e-4611-b6ed-ea599dafc85e/vlatest/overview)

`research-console` is an Agent Package for gathering public sources, extracting structured content and producing research briefs. Version **0.1.3** declares APDS **agentpm / 1.0.0** and selects `@zack/research-brief-playbook@0.1.1`.

## Composition

The research Skill supplies the authored procedure and these exact inherited Tools:

| Tool                       | Version  |
| -------------------------- | -------- |
| `@zack/web-page-extract`   | `0.1.4`  |
| `@zack/robots-aware-crawl` | `0.1.3`  |
| `@zack/document-convert`   | `0.1.1`  |
| `@zack/table-extract`      | `0.1.1`  |
| `@zack/markdown-chunk`     | `0.1.2`  |
| `@zack/summarize-text`     | `0.1.11` |

The direct `@zack/translate-text@0.1.5` Tool remains available for multilingual output. Example tasks include summarizing a public article and assembling a brief from a small set of public sources, documents and tables.

This Agent deliberately has **no Loop**. It is a valid composition definition, but the built-in Harness cannot run it. Use a consumer that provides its own compatible orchestration; installing the package or its Skill does not start research or configure model credentials.

## Install and inspect

Use the current released AgentPM CLI, Node **20+** and Python **3.11+**. After this release is published:

```bash
mkdir research-check
cd research-check
agentpm init --name research-check
agentpm install @zack/research-console@0.1.3
agentpm install --frozen
agentpm harness @zack/research-console@0.1.3 --json
```

The last command is a diagnostic: expect a no-Loop/not-runnable result, not a successful execution. Inspect the installed Agent/Skill manifests, Skill manual and `agent.lock` for the exact selected graph. The [Node research consumer](../../agent-app-research-node/README.md) demonstrates independent model orchestration and Skill loading; its own pins are updated separately.

Page extraction/crawling requires network access, while document conversion and chunking can use local inputs. Summarization and translation need their documented provider credentials and may incur model charges. Follow the [research Skill instructions](../../skill-packages/research-brief-playbook/SKILL.md); do not treat declared dependencies as evidence that local execution is ready.

## Develop and publish

[Source](https://github.com/agentpm-dev/agentpm-examples/tree/main/agent-packages/research-node)

From this package directory:

```bash
agentpm lint --strict
agentpm lint --strict --apds packaged --package-root .
agentpm package --strict --machine --output /tmp/research-console-build
```

Publish the new prepared version through the normal namespace/signing flow after dependency-content checks pass. Keep old releases unchanged and regenerate consumer locks by real installation after publication. No Loop is added merely to make this composition appear runnable.
