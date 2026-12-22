<a id="guide-title"></a>
# Prepare your first maintainer handoff

Install a real, versioned Agent Package and use Harness—AgentPM's built-in Runner—to prepare a short maintainer handoff from supplied text. No repository access is needed.

Prepare a concise handoff that identifies disappearing search results, the refresh workaround and the missing regression test.

Package: @zack/devwork-copilot@0.1.12

Recipe: try-maintainer-handoff@revision-004

**Prerequisites**

- A terminal on macOS or Linux (Homebrew) or Windows (Scoop and PowerShell). If you work in WSL, install and run AgentPM inside WSL; do not mix WSL and native Windows installations. Choose only the commands for your shell.
- A compatible local Python 3.11+ and Node 20+ runtime for this selected Agent Package and its dependencies. The CLI installation and version check are shown below.
- An OpenAI API key with access to gpt-6-luna. The example calls a paid model. If a model-backed Tool is invoked, its own usage can add cost.

This is a paid model-backed example. Budget under US$0.01 for the short supplied task at current Luna prices; this is an estimate, not a guarantee. Input length, model usage, provider pricing and model-backed Tool calls affect the actual charge.

<a id="cli-install"></a>
## Install and verify the AgentPM CLI

Required step.

Choose one CLI installation command for your platform. On macOS/Linux use Homebrew in a Bash-compatible shell; on native Windows use Scoop in PowerShell. If you use Windows Subsystem for Linux, install the CLI and run all later steps inside WSL instead of switching between shells. Verify the CLI version afterward. These are setup commands, not Agent Package execution.

**Install and verify the AgentPM CLI** · Command · bash

```bash
brew tap agentpm-dev/tap
brew install agentpm
```

**Install and verify the AgentPM CLI** · Command · powershell

```powershell
scoop bucket add agentpm https://github.com/agentpm-dev/scoop-bucket
scoop install agentpm
```

**Install and verify the AgentPM CLI** · Command · bash

```bash
agentpm --version
```

Check: `agentpm --version` shows a CLI version compatible with this recipe (0.1.49 or later). Stop and fix CLI installation before proceeding.

<a id="install"></a>
## Install in a new workspace

Required step.

Work in a fresh directory on the same machine and in the same shell used for later steps. Install the selected immutable published Agent Package and its dependencies; the resulting agent.lock records resolved versions. This is package installation, not a Run. Public installation does not require an AgentPM login.

**Install in a new workspace** · Command · bash

```bash
mkdir agentpm-starter
cd agentpm-starter
agentpm install @zack/devwork-copilot@0.1.12 --require-signature --require-attestation
```

**Install in a new workspace** · Command · powershell

```powershell
mkdir 'agentpm-starter'
cd 'agentpm-starter'
agentpm install '@zack/devwork-copilot@0.1.12' --require-signature --require-attestation
```

Check: Installation succeeds and records agent.lock.

<a id="configure"></a>
## Configure the Runner

Required step.

Save both shown files inside the installed workspace using your text editor. The Harness configuration selects the model, limits and redacted trace policy. The consumer context gives the agent task guidance. Access is controlled separately by bindings, Loop policy and runtime authorization. Keep credentials outside these files.

**agentpm.harness.json** · Configuration · json

Save as `agentpm.harness.json`.

```json
{
  "version": 1,
  "model": {
    "provider": "openai",
    "model": "gpt-6-luna",
    "options": {
      "reasoning_effort": "none"
    }
  },
  "scopes": {
    "user": "local-maintainer",
    "repository": "example/repository"
  },
  "runtime": {
    "limits": {
      "max_steps": 3,
      "max_model_calls_per_phase": 3,
      "max_actions_per_phase": 4,
      "max_tool_call_repairs": 0,
      "max_structured_output_repairs": 0,
      "max_memory_operation_repairs": 0
    }
  },
  "trace": {
    "enabled": true,
    "level": "normal",
    "content": "redacted"
  }
}
```

**maintainer-context.md** · Source File · text

Save as `maintainer-context.md`.

```text
This workspace is for reviewing supplied maintainer notes. It has no authorization to fetch GitHub data or perform repository writes. Use only the supplied text and produce a concise human-readable handoff. Do not change stored Memory for this task.
```

Check: The model, limits, scopes and consumer context match the files shown.

<a id="credential"></a>
## Set the model credential

Required step.

Set the credential in the same terminal. Choose the syntax for your shell. Do not commit credentials.

**Set the model credential** · Command · bash

```bash
export OPENAI_API_KEY=your-key
```

**Set the model credential** · Command · powershell

```powershell
$env:OPENAI_API_KEY='your-key'
```

Check: The selected provider can read the credential in this terminal.

<a id="preflight"></a>
## Check Runner readiness

Required step.

Preflight reports whether this selected Agent Package, Runner and local environment appear ready; it does not execute the agent. Inspect warnings, fix missing provider credentials or interpreter prerequisites, and rerun preflight before continuing.

This example can run with a limited Knowledge-support warning.

**Check Runner readiness** · Command · bash

```bash
agentpm harness @zack/devwork-copilot@0.1.12 --json
```

**Check Runner readiness** · Command · powershell

```powershell
agentpm harness '@zack/devwork-copilot@0.1.12' --json
```

Check: Read preflight diagnostics before continuing.

<a id="run"></a>
## Run the supplied task

Required step.

Save the supplied prompt to starter-prompt.txt, then execute one headless Harness Run from the same workspace. The result is based only on the note in the prompt. Harness writes a structured report at first-run.json and a JSONL event trace in the local runtime state directory.

**starter-prompt.txt** · Source File · text

Save as `starter-prompt.txt`.

```text
Summarize this issue note as an abstract of at most 60 words for the next maintainer. Preserve the problem, workaround and next action. Changing search filters sometimes makes all results disappear. I reproduced it on mobile and desktop. Refreshing the page restores the results. We should add a regression test before merging a fix. Work only from this note; repository access is not needed.
```

**Run the supplied task** · Command · bash

```bash
agentpm harness @zack/devwork-copilot@0.1.12 --headless --input-file starter-prompt.txt --report first-run.json
```

**Run the supplied task** · Command · powershell

```powershell
agentpm harness '@zack/devwork-copilot@0.1.12' --headless --input-file starter-prompt.txt --report first-run.json
```

Check: Inspect first-run.json for the actual terminal status; provider and limit failures are not success.

<a id="expected"></a>
## What to expect

Required step.

The wording is model-dependent, but it should cover the problem, workaround and action from the supplied note. Compare the output and report with this illustrative example.

**What to expect** · Expected Output · text

```text
Problem: Changing search filters can hide all results on mobile and desktop.
Workaround: Refresh the page to restore the results.
Next action: Add a regression test before merging the fix.
```

Check: The wording may vary; handed_off means the next step belongs to a maintainer.

<a id="report"></a>
## Inspect the Run report

Required step.

Inspect first-run.json and its trace_path. Look for the actual terminal status, terminal output and any phases or actions recorded. Harness Run artifacts are separate from the installed package files. The next page shows how to read the report and selected JSONL events.

**Inspect the Run report** · Command · bash

```bash
cat first-run.json
```

**Inspect the Run report** · Command · powershell

```powershell
Get-Content first-run.json
```

Check: Identify the terminal status and recorded actions.

<a id="tui"></a>
## Use the interactive TUI

Optional step.

Optional: open the interactive Harness interface from the same configured workspace for follow-up prompts. This starts a new interactive session; it is not needed for the successful headless first run.

**Use the interactive TUI** · Command · bash

```bash
agentpm harness @zack/devwork-copilot@0.1.12 --input-file starter-prompt.txt
```

**Use the interactive TUI** · Command · powershell

```powershell
agentpm harness '@zack/devwork-copilot@0.1.12' --input-file starter-prompt.txt
```

Check: The terminal UI opens; execution still depends on the selected model and local readiness.

**Expected outcome**

A concise handoff that identifies disappearing search results, the refresh workaround and the missing regression test. The agent may finish without invoking a Tool. Check the terminal status and recorded report: a handed_off status can be an appropriate successful outcome when the next action belongs to a maintainer; provider or limit failures are not success.

<a id="next-steps"></a>
## Next steps

[Understand your first Run](/docs/v0.2/start/understand-your-first-run)

[Build an Agent Package](/docs/v0.2/start/build-an-agent-package)
