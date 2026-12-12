# research-assistant-node

`research-assistant-node` is a published AgentPM workflow template for bootstrapping a Node SDK research assistant project.

It generates a local project that:

- installs the declared research tools through AgentPM
- loads those installed tools with the Node SDK
- runs an interactive OpenAI-powered research console
- keeps the generated `agent.json` editable so users can change the tool set later

## SDK compatibility update

Version **0.1.2** generates apps with SDK **0.1.17+** and requires AgentPM CLI
**0.1.43+** on PATH (or configured through `AGENTPM`). This release preserves the SDK interfaces and updates the declared package dependencies.

## Generated project shape

The scaffold includes:

- `README.md`
- `.env.example`
- `package.json`
- `tsconfig.json`
- `src/main.ts`
- `test/main.test.js`

The generated root `agent.json` is synthesized by `agentpm new` from the template dependency declarations.

## Tool set

This template currently installs:

- `@zack/web-page-extract`
- `@zack/robots-aware-crawl`
- `@zack/document-convert`
- `@zack/table-extract`
- `@zack/markdown-chunk`
- `@zack/summarize-text`
- `@zack/translate-text`

## Local development

From this template package directory:

```bash
agentpm lint
```

To verify the scaffold locally before publish:

```bash
agentpm new . ../research-assistant-node-test
```

After publish, generate a test project with:

```bash
agentpm new @zack/research-assistant-node@0.1.2 my-research-app
```

## Release dependency pins

- `@zack/web-page-extract@0.1.4`
- `@zack/robots-aware-crawl@0.1.3`
- `@zack/document-convert@0.1.1`
- `@zack/table-extract@0.1.1`
- `@zack/markdown-chunk@0.1.2`
- `@zack/summarize-text@0.1.11`
- `@zack/translate-text@0.1.5`

These are the exact published package versions requested by this Template.
`agentpm new` installs dependencies and records the resolved workspace; it does
not execute the suggested commands or configure provider credentials.

This Template declares APDS `agentpm / 1.0.0`. Generated root and packaged local
Agent definitions retain their own identities; scaffolding does not make them
Runner-ready. Existing generated projects are updated separately.
