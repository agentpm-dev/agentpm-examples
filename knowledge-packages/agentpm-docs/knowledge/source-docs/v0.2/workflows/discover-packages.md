# Discover packages

The **AgentPM Registry** is where developers publish and discover versioned Agent Packages, reusable Components and project Templates. You can browse public packages without creating an account. The AgentPM CLI installs the packages you select into your project.

Before installing a package you find, ask: **What does this artifact provide, which version am I looking at, and what would my project need in order to use it?**

Use this page to evaluate a package, alongside the detailed documentation for its artifact kind; publication alone does not establish readiness on your machine.

## 1. Start with Explore

Open [Explore](/explore) to browse the public Registry or enter a search term. Results can include **Agent Packages**, the six **Component** kinds, **Templates**, and publisher **Namespaces**. A namespace is a named publisher identity and catalog, such as `@zack`; it is not itself a package.

Begin by choosing the kind you need. For example:

- **Agent Package:** a complete authored agent-system definition you might want to run with a compatible Runner.
- **Tool:** an independently callable operation, perhaps from your own application.
- **Template:** a starter that generates a project you can customize.

Use the kind and other available filters to narrow results, and the selected sort to explore relevant or recently published artifacts. Search ranking, installs and stars can help you navigate a catalog, but **popularity is not proof of quality, safety, compatibility or successful execution**. For every exact sort rule and advanced filter, use [Registry discovery reference](/docs/v0.2/reference/registry-discovery).

## 2. Open a package and select a release

Open a result to see its package detail page. A package can have many published versions; inspect the **selected release** instead of assuming the latest is the one your project uses.

For an example of an authored agent system, inspect the published [@zack/devwork-copilot@0.1.12](https://agentpackagemanager.com/agents/3199cd1c-dfe1-4f08-92a9-fdebef838c86/v0.1.12/overview). It brings together a maintainer Loop with Component dependencies. Before installing it, look at its composition, declared Loop, prerequisites and selected-version evidence.

Use the version selector to distinguish an exact version from a moving latest-stable selection, then confirm that the installation command refers to the version you intended to evaluate.

The **Latest stable** panel refers to the highest non-yanked stable version, even when you are viewing another release. If none exists, choose an explicit published version. Sign in to add or remove a star from the package header. Stars belong to the package, so your selection applies across its versions.

## 3. Inspect what matters for the kind

Different artifacts need different questions, so use this table as a **starting checklist** alongside their technical references.

| Artifact                | Look at first                                                                    | Learn more                                                                                           |
| ----------------------- | -------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------- |
| **Agent Package**       | Dependencies and bindings, Loop, Runner and provider requirements                | [Agent Packages](/docs/v0.2/concepts/agent-packages), [Composition](/docs/v0.2/concepts/composition) |
| **Tool**                | JSON input/output schema, runtime, interpreter, required environment             | [Tools](/docs/v0.2/components/tools)                                                                 |
| **Skill**               | Main instructions, declared references and any inherited Tool dependencies       | [Skills](/docs/v0.2/components/skills)                                                               |
| **Knowledge**           | Context or vector mode, source/corpus preparation and retrieval requirements     | [Knowledge](/docs/v0.2/components/knowledge)                                                         |
| **Memory Blueprint**    | Spaces, record types, lifecycle operations and supported Memory Runtime          | [Memory Blueprints](/docs/v0.2/components/memory)                                                    |
| **Instruction Profile** | Authored role, objectives, communication style and compatibility hints           | [Instruction Profiles](/docs/v0.2/components/profiles)                                               |
| **Loop**                | Phases, outcomes, transitions, limits and access restrictions                    | [Loops](/docs/v0.2/components/loops)                                                                 |
| **Template**            | Files it generates, declared dependencies, variables, intended execution surface | [Use a Template](/docs/v0.2/templates/use)                                                           |

## 4. Read evidence without overinterpreting it

A selected package release may expose source files, author metadata, a declared APDS standard and Health & Security information. When available, ask:

- **Definition:** Is the authored manifest understandable? Does it declare the expected dependencies and interface?
- **Conformance:** What was actually validated—standalone declaration, resolved graph or packaged artifact? A declared standard is not by itself a passing check.
- **Integrity and signing:** Is a signature or Registry attestation present, and who produced or verified it? The presence of a badge is not equivalent to _your_ independent verification.
- **Runtime and dependencies:** Does this selected version require a provider, API key, compatible interpreter, model, external service or particular platform?
- **Source and maintenance:** Can you inspect the publisher, README and history? Are relevant checks unavailable or unknown?
- **License:** Public visibility does not imply an open-source license. Check the publisher's declared license before reuse.

Treat **not evaluated**, **unknown** and **not available** as different from passing. A valid published artifact can still be incompatible with your environment. The meaning of signing, scans, badges and package health is explained in [Package health](/docs/v0.2/security/package-health) and [Validity and readiness](/docs/v0.2/concepts/validity-and-readiness).

## 5. Inspect a publisher's catalog

A publisher's namespace page lets you review its public Agent Packages, Components and Templates together. Publisher-pinned items are choices made by that publisher; they are not a universal ranking or endorsement by AgentPM.

You can use the namespace's catalog filters and package versions to inspect related releases. Private catalogs appear only when you are authorized; see [Private packages](/docs/v0.2/workflows/private-packages).

:::details[Keyboard shortcuts]

Use **Tab** and **Shift-Tab** to move between controls, or **Skip to content** to bypass the header. **Command-K** on macOS or **Ctrl-K** focuses search when you are not editing another field. Code areas support keyboard scrolling; copy controls announce success or failure. **Escape** closes dialogs and returns focus to their opening control.

:::

## Next: install intentionally

Once you've selected the **kind, qualified package name and version**, continue to [Install and update](/docs/v0.2/workflows/install-and-update). If the artifact is a Template, follow [Use a Template](/docs/v0.2/templates/use) to generate a project instead.

If you want to share an Agent Package you've found, see [Share an Agent Package](/docs/v0.2/workflows/share-an-agent-package). Sharing a link does not install or execute anything.
