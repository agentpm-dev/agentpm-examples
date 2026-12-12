# web-page-extract

Fetch a web page and return cleaned page content, metadata, and normalized links.

## Why install it

Most agent systems need a reliable first-step web ingestion primitive. This tool gives you one packageable contract for page fetch + cleaning instead of rebuilding the same fetch/parse glue inside every agent.

## Inputs

- `url`: page URL to fetch
- `format`: `markdown` or `text`
- `include_links`: include extracted links
- `timeout_ms`: request timeout
- `max_chars`: output content cap

## Outputs

- `url`: original requested URL
- `final_url`: final fetched URL after redirects
- `title`
- `canonical_url`
- `published_at`
- `byline`
- `excerpt`
- `format`
- `content`
- `links`
- `metadata`

## Local development

Requires Node.js **20 or newer**, pnpm and an APDS-aware AgentPM CLI. Install the repository workspace dependencies with `pnpm install` from the repository root, then run the commands below from this Tool directory.

The source code for this tool can be found [here](https://github.com/agentpm-dev/agentpm-examples/tree/main/tools-node/web-page-extract)

Test:

```bash
pnpm test
```

Build:

```bash
pnpm build
```

## Example invocation

```bash
printf '%s' '{"url":"https://example.com","format":"markdown"}' | node dist/index.js
```

## Validate and package

From this directory after building `dist/`:

```bash
agentpm lint --strict
agentpm lint --strict --apds packaged --package-root .
agentpm package --strict --machine
```

The archive includes this README and the declared runtime files. Packaging does
not publish or execute the Tool.

## Install and run

From a consumer workspace after publication:

```bash
agentpm install @zack/web-page-extract@0.1.4
agentpm run @zack/web-page-extract@0.1.4 --input-file input.json
```

Use input matching the example above. The URL-based Tool makes HTTP requests when explicitly run; use sources you are authorized to access.
