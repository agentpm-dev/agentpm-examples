# slack-post-message

Version **0.1.3** declares APDS **agentpm / 1.0.0** and runs on Node **20+**.

Post or update Slack messages using a compact action surface for agent notifications.

## Why install it

Many useful agents need to report status or deliver results back to people. This tool gives agents a portable Slack notification primitive instead of custom Slack client code inside every app.

## Inputs

- `action`: `post_message` or `update_message`
- `channel`: Slack channel ID
- `text`: primary message text
- `thread_ts`: optional thread timestamp for replies
- `ts`: message timestamp for update actions
- `blocks`: optional Slack block kit payload

## Outputs

- `action`: executed action name
- `channel`: Slack channel ID
- `ts`: created or updated message timestamp
- `message`: normalized Slack message payload
- `metadata`: request metadata such as whether a thread was targeted

## Environment variables

- `SLACK_BOT_TOKEN`: required bot token
- `SLACK_API_BASE_URL`: optional API base URL override

## Develop and test

From this package directory:

```bash
pnpm install
pnpm test
pnpm build
agentpm lint --strict
agentpm lint --strict --apds packaged --package-root .
agentpm package --strict --machine --output /tmp/slack-post-message-build
```

The existing tests mock Slack requests and do not send messages. The build packages the bundled Node entrypoint; a consumer does not need this source checkout or a separate npm install.

## Install and run

After this version is published, install it in a consumer workspace:

```bash
agentpm install @zack/slack-post-message@0.1.3
```

Prepare `payload.json` using an authorized channel and reviewed message:

```json
{
  "action": "post_message",
  "channel": "C123456",
  "text": "The release is available"
}
```

The following sends a real Slack message. Set the bot token and obtain authorization before running it:

```bash
export SLACK_BOT_TOKEN='your-bot-token'
agentpm run @zack/slack-post-message@0.1.3 --input-file payload.json
```

For updates, use `update_message` with the existing message's `ts`; for a thread reply, supply `thread_ts`. `SLACK_API_BASE_URL` is an optional override for deliberate local/test endpoints. Tool errors retain `ok: false` and a structured error; a zero process exit alone does not establish that Slack accepted the action.

[Source](https://github.com/agentpm-dev/agentpm-examples/tree/main/tools-node/slack-post-message). Older published releases remain unchanged. Installation does not send a message or authorize later actions.
