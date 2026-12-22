# Composition

**Composition** describes how an Agent Package brings reusable parts into one authored agent system: which Components it depends on and where they are intended to participate.

Imagine an assistant that helps maintainers review issues. It might summarize notes, consult a review procedure and move through phases such as inspecting an issue and handing work off. Those responsibilities can be described as separately reusable packages rather than one inseparable application.

## Start with the parts

An Agent Package may reference any of the six [Component kinds](/docs/v0.2/concepts/artifact-types#components-independently-reusable-parts):

- **Tool** can summarize a note.
- **Skill** can provide an issue-review procedure.
- **Knowledge** can supply maintainer guidance.
- **Loop** can describe phases and possible outcomes.

This example illustrates one composition; a package may use more kinds, fewer kinds or no Components at all.

**A maintainer Agent Package and its referenced Components**

The Agent Package is the versioned definition. The diagram shows representative declared relationships, not the sequence of a Run, and not every part must be present in every Agent Package. The exact published devwork-copilot manifest contains additional Component declarations and bindings beyond this simplified view.

- Diagram element: Agent Package
- Diagram element: Tool: summarize-text
- Diagram element: Skill: issue-triage-playbook
- Diagram element: Knowledge: devwork-maintainer-guide
- Diagram element: Loop: devwork-triage-loop
- The Agent Package declares its referenced Components and their required package versions.
- Bindings describe where declared Components participate in the workflow.
- The Loop can further restrict which activities may occur in a phase; installation itself does not execute the workflow.

## Dependencies: what the package needs

A **dependency** references another package that is part of the authored system. Dependencies can have exact version requirements so the selected versions can be resolved and recorded during installation.

The published `@zack/devwork-copilot@0.1.12` declares, among other Components, this Tool and Skill:

**Illustrative** · json

```json
{
  "tools": [
    { "name": "@zack/summarize-text", "version": "0.1.12" }
  ],
  "skills": [
    { "name": "@zack/issue-triage-playbook", "version": "0.1.1" }
  ]
}
```

**Manifest excerpt, not a standalone valid `agent.json`.** These fields are reproduced from the published example's authored source. Other required fields and dependencies are intentionally omitted. The [Manifest reference](/docs/v0.2/reference/manifest) explains the complete structure.

A dependency identifies **what belongs to the system**, while bindings describe **where a capability participates**.

## Bindings: where the parts participate

A **binding** describes where a declared Component is intended to be available, either globally or in named Loop phases.

For example, a maintainer system might use an Instruction Profile throughout a Run, while making a summarization Tool available only when inspecting or drafting an issue.

The important distinction is:

- **Dependency:** this Tool or other Component is part of the Agent Package.
- **Binding:** this declared Component participates in these parts of the agent's workflow.

Bindings refer to declared dependencies rather than creating new ones. Some Components, including Skills, can bring their own declared dependencies. For example, a Skill may declare Tools that participate where that Skill is bound.

For exact fields, inherited Tool participation and Memory operation semantics, consult the [Manifest reference](/docs/v0.2/reference/manifest), [Skills](/docs/v0.2/components/skills) and [Memory contracts](/docs/v0.2/reference/memory-contracts).

## A Loop can further restrict access

A **Loop** describes phases, possible outcomes and transitions. It can also declare access policy for activities in a phase.

A binding does not override that policy. A Tool can be a declared dependency and bound for participation without being usable in a phase whose Loop access rules prohibit Tools.

Think of the three roles this way:

| Question                                                | Answered by            |
| ------------------------------------------------------- | ---------------------- |
| What reusable parts belong to the Agent Package?        | **Dependencies**       |
| Where are those declared parts intended to participate? | **Bindings**           |
| What kinds of activity does a workflow phase allow?     | **Loop access policy** |

The Runner must interpret the supported composition and enforce the relevant execution constraints. The declaration alone does not start a Tool or a Run.

For more, read [Loops](/docs/v0.2/components/loops), [Loop authoring](/docs/v0.2/components/loops/author), and the [APDS 1.0.0 specification](/standards/agentpm/1.0.0).

## Keep versions and execution separate

An installation selects exact dependency versions and records the result in `agent.lock`. Different packages can have different dependencies or version requirements.

For exact resolution and conflict rules, see the [Install reference](/docs/v0.2/reference/cli/install) and [Harness troubleshooting](/docs/v0.2/run/troubleshooting#start-with-the-symptom).

A composed definition can also be valid without a Loop. That doesn't make it executable through Harness. [Validity and readiness](/docs/v0.2/concepts/validity-and-readiness) explains why.

## Explore next

Read [Build an Agent Package](/docs/v0.2/start/build-an-agent-package) when you want to author a composition, or [Artifact types](/docs/v0.2/concepts/artifact-types) when you want to revisit the individual kinds. The [Manifest reference](/docs/v0.2/reference/manifest) and [APDS specification](/standards/agentpm/1.0.0) are the places for complete syntax and normative interpretation rules.
