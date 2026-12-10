# slack-status-update

`slack-status-update` is an AgentPM Skill for drafting and sending concise operational Slack updates. Version **0.1.1** declares APDS **agentpm / 1.0.0** and pins `@zack/slack-post-message@0.1.3`.

It supports status posts, incident-thread replies and updates to an existing message. The authored procedure asks the user to confirm the destination, facts and next action. When only a draft is requested, stop at the draft. Installing a Skill does not authorize or send a message.

This is the concrete export-to-publish example in this repository: it starts from the `agentpm export --skill` pattern and supplies a complete authored Skill package.

## Files

- [SKILL.md](SKILL.md): workflow guidance.
- [references/tool-contract.md](references/tool-contract.md): exact Tool dependency and interface.
- [references/examples.md](references/examples.md): message patterns and JSON payload examples.
- [scripts/run.sh](scripts/run.sh): wrapper for inline JSON, `--input-file` or normal `agentpm run` passthrough.

## Develop and validate

From this package directory:

```bash
agentpm lint --strict
agentpm lint --strict --apds packaged --package-root .
bash -n scripts/run.sh
agentpm package --strict --machine --output /tmp/slack-status-update-build
```

The exact selected Tool version must be published and pass dependency-content validation before publishing this Skill. Keep old Skill versions unchanged.

## Install and use

After this version and its dependency are published, install from a consumer workspace:

```bash
agentpm install @zack/slack-status-update@0.1.1
```

Read the installed Skill manual and review the payload/destination before executing its helper. To send an authorized message from a saved payload:

```bash
export SLACK_BOT_TOKEN='your-bot-token'
bash .agentpm/skills/zack/slack-status-update/0.1.1/scripts/run.sh --input-file payload.json
```

This makes a real Slack request. The installed Tool requires Node **20+** and the bot token. The wrapper selects the Tool identity from the workspace's installed dependency graph; the Skill's manifest pins version `0.1.3`. Inspect the returned JSON for application errors even when the process exits successfully.

[Source](https://github.com/agentpm-dev/agentpm-examples/tree/main/skill-packages/slack-status-update). The Skill guides a compatible consumer; it is not an executable Agent Package or a guarantee of runtime enforcement.
