# Publishing from GitHub Actions

Two independent maintained examples live in this repository:

| Package         | Directory                     | Release tag                  | Publication                                     |
| --------------- | ----------------------------- | ---------------------------- | ----------------------------------------------- |
| summarize-text  | tools-python/summarize-text   | `summarize-text/v<version>`  | Python release with one portable `any` artifact |
| devwork-copilot | agent-packages/devwork-python | `devwork-copilot/v<version>` | One legacy Agent artifact                       |

`publish-examples.yml` selects only the tagged package, checks its manifest
version, packages without Registry credentials, then signs/publishes in a
separate job. Publishing the Agent does not publish its Tools or change their
versions. Both workflows retain normal manual `agentpm publish` support.

A separate `native-release-check/v<version>` tag runs
`publish-native-example.yml`: four native runners compile a small C helper,
package their concrete-target payloads, and upload build bundles. One final job
requires all four builds and performs one atomic release publication. Native
Python dependencies do not make summarize-text's own source archive native.

The native release matrix is Apple Silicon macOS (`aarch64-apple-darwin`), Intel
macOS (`x86_64-apple-darwin`), Linux x86-64 (`x86_64-unknown-linux-gnu`) and Windows
x64 (`x86_64-pc-windows-msvc`). A missing or failed Windows build blocks the same
final publication as any other required target. The installer verifies the CLI
release checksum before extracting Unix `.tar.gz` or Windows `.zip` assets,
then adds the native executable directory to PATH.

The native example's current source is **0.1.1**, with an explicit APDS 1.0.0
declaration and pinned schema URL. It is prepared for a future publication;
the already-published 0.1.0 release and its historical tag remain unchanged.

## Setup

Use released CLI **0.1.48** (the tested version) or a later compatible version supporting
`agentpm package`, `publish --build` and `--key-file`. CLI 0.1.40 predates these
commands; 0.1.42 also verifies the original `agentpm.tool.signature.v1` author
signatures used by historical dependencies such as `github-issues@0.1.1`.
The following setup configures real production publication, but does
not trigger a release. Configure GitHub before pushing any release tag.

### 1. Enable the workflows

Open the [examples repository](https://github.com/agentpm-dev/agentpm-examples).
Make sure the publishing workflows, local setup action and scripts have been
merged into the commit you will tag. Under **Settings → Actions → General**,
ensure the repository's Actions policy permits the actions referenced by the
workflows. They request only `contents: read`; no write-enabled GitHub token or
GitHub PAT is needed for these public repository downloads. An organization
allowlist must permit the referenced `actions/*`, `astral-sh/setup-uv` and the
repository's local setup action.

### 2. Add repository variables

Go to **Settings → Secrets and variables → Actions → Variables**, then use
**New repository variable** for each row:

| Name                   | Production example value                                  |
| ---------------------- | --------------------------------------------------------- |
| `AGENTPM_CLI_VERSION`  | `0.1.48` (no leading `v`)                                 |
| `AGENTPM_NAMESPACE`    | `zack` (no leading `@`; use your own namespace in a fork) |
| `AGENTPM_REGISTRY_URL` | `https://api.agentpackagemanager.com`                     |

Keep these at **repository scope**, because selection and build jobs need them
before entering the publishing environment. The setup action downloads the
exact CLI version and verifies its release checksum. A development Registry
must be reachable from hosted runners and have a CLI-trusted signing root;
localhost on your computer is not reachable from GitHub.

### 3. Create the publishing environment

Go to **Settings → Environments → New environment**, name it exactly
`agentpm-publishing`, then click **Configure environment**. If it already exists,
edit it. Under **Deployment branches and tags**, select **Selected branches and
tags**. Add these three rules, choosing **Tag** as the ref type for each:

```text
summarize-text/v*
devwork-copilot/v*
native-release-check/v*
```

Do not choose branch rules or restrict the environment to `main` alone: these
workflows run from tags. Optionally add yourself as a **Required reviewer**
where your GitHub plan supports it. If you are the only approver and trigger
the release yourself, leave **Prevent self-review** unchecked. Both `publish`
and `verify` jobs use this environment, so either may wait for approval. Approve
waiting jobs from the workflow run's **Review deployments** control.

### 4. Add environment secrets

Inside **Settings → Environments → agentpm-publishing**, use **Add environment
secret** for each row. Store these here rather than as repository variables:

| Name                       | Value to paste                                                                                                                                                                                                                              |
| -------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `AGENTPM_TOKEN`            | An **AgentPM** Personal Access Token with `packages:publish`, belonging to an account allowed to publish in the selected namespace. Create/copy one from your AgentPM profile's Personal access tokens section. This is not GitHub's token. |
| `AGENTPM_SIGNING_KEY_JSON` | The entire existing **encrypted StoredKeyV1 JSON file** for an author key registered as an active trusted signer in that namespace. Include its outer braces and all fields.                                                                |
| `AGENTPM_KEY_PASSPHRASE`   | The passphrase that decrypts that author key, stored separately from the JSON.                                                                                                                                                              |
| `OPENAI_API_KEY`           | An OpenAI API key for summarize-text's successful post-publication verification. This real Tool call incurs provider usage; Agent installation checks and the native fixture do not need it.                                                |

To choose an existing author key locally:

```bash
agentpm keys list
```

This lists key IDs, labels and creation times, not their filesystem paths. On
macOS, the encrypted record for `<KEY_ID>` is at
`~/Library/Application Support/com.agentpm.AgentPM/keys/<KEY_ID>.json`.
For example, after replacing the placeholder, this copies the complete file
directly to the clipboard for the GitHub secret form without printing it:

```bash
pbcopy < "$HOME/Library/Application Support/com.agentpm.AgentPM/keys/<KEY_ID>.json"
```

Reuse a currently trusted author key if you have one. For a new key, run
`agentpm keys generate --label "GitHub publishing"`; it prints the saved path
on your platform. Export **only its public key** and register it before using
the encrypted record in CI:

```bash
agentpm keys export --key-id <KEY_ID> --out author-public-key.txt
agentpm --base-url https://api.agentpackagemanager.com namespace add-signer \
  --namespace your-namespace --label "GitHub publishing" --pubkey author-public-key.txt
```

`keys export` produces public registration material, not the encrypted JSON
needed by `AGENTPM_SIGNING_KEY_JSON`. Do not use an unencrypted seed, the
Registry attestation private key, or the offline Registry root key. Keep the
encrypted file and passphrase out of commits, workflow YAML and logs.

### 5. Check setup before tagging

Confirm that all three repository variables, the environment's three **tag**
rules and the four environment secret names are present. An empty secret or
untrusted/revoked author key will prevent a successful signed publication.
These workflows have tag triggers, not a manual **Run workflow** button; merging
the files or saving settings alone does not publish anything. The PR workflow
`Publishing example contracts` runs fixture checks without these secrets.

Only after preparing a new package version as described below should you push
its matching release tag. Then watch **Actions → Publish maintained examples**
or **Actions → Publish native release example**, approve any environment waits,
and check both publication and all clean-consumer verification jobs.

For GitHub's current UI and plan-specific environment availability, see
[repository variables](https://docs.github.com/en/actions/how-tos/write-workflows/choose-what-workflows-do/use-variables)
and [environments and secrets](https://docs.github.com/en/actions/how-tos/deploy/configure-and-manage-deployments/manage-environments).

The public namespace must be installable by the verification jobs. Build jobs
receive no Registry/signing/model secrets. Publication materializes the encrypted
key in a private temporary file and removes it when the job exits. Never turn
on shell tracing around secrets. AgentPM OIDC/keyless trusted publishing remains
future work; these examples use a PAT.

Only the summarizer's build installs developer uv with `setup-uv`, because it
runs `uv sync` and its implementation tests. The Agent build does not use uv.
All clean-consumer jobs use Python 3.11 from the CLI setup action and let
AgentPM acquire its own pinned resolver and provision Tool dependencies;
they do not initialize or save a separate `setup-uv` cache.

## Prepare a maintained release

The previously verified Agent releases were `devwork-copilot` **0.1.11**, `ops-console` **0.1.6**, and `research-console` **0.1.3**. Their actual archives, READMEs, selected graphs and trusted exact-version installs/frozen replay are verified. Their READMEs contain latest-stable Cards; local Markdown previews and all three actual GitHub README Cards are owner-approved. Do not republish these versions or push their release tags again. Preserve existing consumer pins until their separately tested updates.

The maintained `ops-console` source and selected consumer workspaces now use
`@zack/ops-console@0.1.7`. The verification statement above describes the
recorded earlier releases; it is not a new verification of 0.1.7.

The current published versions are `summarize-text` **0.1.11** and
`devwork-copilot` **0.1.11**, which selects
`@zack/summarize-text@0.1.11`. Both manifests declare APDS `agentpm / 1.0.0`.
Use CLI **0.1.48** for these authoring checks and set the repository variable
`AGENTPM_CLI_VERSION` accordingly before tagging. The native example source now
declares APDS 1.0.0 at **0.1.1** and is prepared for a future publication; its
already-published 0.1.0 version remains unchanged.
Those releases and `github-issues` **0.1.2** / `issue-triage-playbook` **0.1.1**
are already public. Do not push their release tags again. The summarizer and
triage Skill source archives match their published artifacts; neither needs
a new version while its packaged content remains unchanged.
For a future changed release, publish and verify its dependencies first. The
original Agent release required `tools-node/github-issues` **0.1.2**, then
`skill-packages/issue-triage-playbook` **0.1.1**, with CLI **0.1.46**; the Agent
selects that corrected Skill/Tool chain. Use normal signed `agentpm publish`
for those dependencies; the maintained tag workflow selects only the tagged
Agent or summarizer, not its dependencies. The native example
can publish its prepared **0.1.1** independently after its corrected source is merged.
Existing consumer workspace locks are updated by a real install after
publication, not by substituting version strings in their installed records.

Update only the intended package's `agent.json.version` (and corresponding
project metadata where applicable). For summarize-text, prepare/review/commit
`agent.lock` before CI; CI replays it and does not refresh dependencies:

```bash
cd tools-python/summarize-text
agentpm publish --dry-run --refresh-python
agentpm lint --strict
```

For a genuinely changed package, review and commit its source, unused version
and lock changes, then push the matching tag. The commands below document the
completed **0.1.11** Tool release; do not run them for an unchanged package:

```bash
git tag summarize-text/v0.1.11
git push origin summarize-text/v0.1.11
```

That command publishes a real version after the environment permits it. Existing
published versions cannot be replaced; do not tag an unchanged already-published
version. An Agent release uses `devwork-copilot/v<agent-version>` independently.
The following similarly documents the completed **0.1.10** Agent release,
not a pending publication. Use a new Agent version only when that package's
own work is prepared and its dependency releases are available:

```bash
git tag devwork-copilot/v0.1.10
git push origin devwork-copilot/v0.1.10
```

Historical first-release example for the four-platform native package (do not
push this already-published tag again):

```bash
git tag native-release-check/v0.1.0
git push origin native-release-check/v0.1.0
```

## What the workflows verify

After the successful publications, follow the
[controlled failure checks](FAILURE_CHECKS.md) to verify that a mismatched tag
and a failed required Windows build prevent publication. They use separate test
tags and an isolated test commit; do not move a published release tag or merge
the deliberately failing source into main. Record the expected failed workflow
runs separately from successful release runs.

The build bundle contains an archive and `package-build.json`. Keep them together
when moving outputs between runners. CI validates archive hashes, embedded
manifest/Python metadata, package identity, required build hosts and unique
artifact targets before publication. A missing/failed target prevents the final
job from running. Mixed `any`/concrete matrix claims fail with the contributing
file diagnostics; correct permissions or packaging inputs and rebuild instead
of silently dropping or relabeling outputs.

After publication, a new consumer installs the exact version with
`--require-signature --require-attestation`. The summarizer performs a real Tool
call using managed dependencies. The Agent check verifies its exact installed
version and declared Tool versions without an SDK or model-driven Agent run.
The native fixture installs and executes its compiled helper on all four
supported example runner targets.

A failed verification job does **not** undo an already-finalized publication.
Inspect the failure and publish a corrected new version if necessary. Keep run
links and exact versions as release evidence. Workflow definitions and local
fixture tests alone are not evidence of a successful hosted publication.

For `unsupported legacy author statement` on a historical dependency, update
the repository variable `AGENTPM_CLI_VERSION` to **0.1.42** or a later compatible
released CLI, then use **Re-run failed jobs**. Updating this repository variable
takes effect in the rerun without moving the tag. The original
`agentpm.tool.signature.v1` label is supported for Tool artifacts while keeping
identity, artifact digest and cryptographic signature verification mandatory.
An already-published Agent version stays published if consumer verification
fails; do not replace its tag or weaken the strict verification flags.

An Agent can retain its legacy publication format while depending on a Tool
that uses the new release format. If finalize returns
`422 invalid_dependency_access`, check that all declared dependency versions
exist and are accessible to the publishing account. Registry dependency
validation must also support new-format Tools; it must not treat this internal
check as an old client's install request. A fix deployed only to the Registry
can be retried with **Re-run failed jobs** on the same tagged workflow; no tag
move or package version change is needed when finalize did not publish.

If a workflow fails during build, including action post-job cleanup, its
dependent publication job is skipped. Fix and merge the workflow before retrying.
GitHub's **Re-run jobs** uses the original tagged commit, so it will not pick up
workflow fixes merged later. If publication never ran and the package version
does not exist in the Registry, the maintainer may move that failed attempt's
tag to the corrected commit; verify those conditions before replacing the tag.
Never move a tag for an already-published version. Alternatively prepare a new
package version and matching tag. This applies to action cleanup errors such as
`setup-uv` trying to save a cache in a job that never used uv.

## Published Template versions

Seven Template versions are now published and verified:
`cli-automation-worker@0.1.1`, `harness-minimal-agent@0.1.2`,
`harness-provider-lab@0.1.2`, `mcp-tool-server@0.1.1`,
`research-assistant-node@0.1.2`, `support-assistant-workspace@0.1.9` and
`triage-worker-python@0.1.4`.
Support’s published archive matches the final retry build and selects the
verified sentiment Tool repair. Its original version/digest and old frozen graph
remain intact. Do not publish the earlier held build or republish any of these
versions.

For a future approved release, publish the tested `package-build.json` with its sibling archive using
`agentpm publish --namespace zack --strict --sign --build <descriptor>`.
Keep the tested descriptor together with its exact archive and verification
results. Do not republish these seven versions. Their actual archive/README hashes, public
generation, strict lint, tests, trusted installs and frozen replay pass on both
CLI builds. No Template tags or Registry publication were performed by the
builder. Old versions and existing consumer pins are preserved.

The owner-published `sentiment-analysis@0.1.6` repair passes independent Registry,
archive/README and genuine trusted install/frozen/runtime checks. Do not republish
it. The support Template now selects this verified Tool in its local reviewer;
its published retry build replaces the earlier held archive.

Retain the exact tested descriptor and archive for each release.

Republishing a Template does not update existing generated apps. Update each
consumer’s authored requests, run `agentpm install`, and verify its tests and
SDK usage. Keep historical package versions and their artifacts unchanged.
