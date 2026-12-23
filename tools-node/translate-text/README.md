# translate-text

Translate text into a target language using OpenAI. Version **0.1.6** declares APDS **agentpm / 1.0.0** and runs on Node **20+**.

## Interface

- Input: `text` and `target_language` strings.
- Success output: `ok: true` and `translated`.
- Failure output: `ok: false` with an `error` object. Unexpected/transport failures also return a nonzero process status.

The entrypoint reads JSON from standard input and emits one JSON object on standard output. `OPENAI_API_KEY` is required; real translation requests can incur OpenAI charges.

The default model is `gpt-6-luna`, using `reasoning_effort: "none"`. Set the optional
`OPENAI_MODEL` environment variable to select another model that supports that
request setting. An unset or empty value uses Luna. Model output can vary.

## Develop and build

From this package directory:

```bash
pnpm install
pnpm test
agentpm lint --strict
agentpm lint --strict --scope packaged --package-root .
agentpm package --strict --machine --output /tmp/translate-text-build
```

The archive contains the bundled `dist/index.js`, this README and the declared [MIT license](LICENSE). No separate Node dependency install is needed after AgentPM installs the bundled Tool.

## Install and run

After this version is published, run from a consumer workspace:

```bash
agentpm install @zack/translate-text@0.1.6
```

Create `input.json`:

```json
{ "text": "Hello world", "target_language": "Spanish" }
```

The following makes a real provider request and can incur charges:

```bash
export OPENAI_API_KEY='your-key'
agentpm run @zack/translate-text@0.1.6 --input-file input.json
```

For local source execution after building, use the same input with:

```bash
node dist/index.js < input.json
```

[Source](https://github.com/agentpm-dev/agentpm-examples/tree/main/tools-node/translate-text). Existing releases remain immutable; installation does not establish provider readiness or start a translation request.
