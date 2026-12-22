# Understand your first Run

You just asked an installed Agent Package to prepare a maintainer handoff from a short note. The visible answer is useful, but there is more to learn: **which package was selected, what Harness prepared, which phases ran, whether a Tool was called, and why the Run ended.**

You do not need to understand the full Harness architecture before using AgentPM. This page shows where to look after your first successful [Try an Agent Package](/docs/v0.2/start/try-an-agent-package) walkthrough.

## Three things to inspect

A headless Harness Run can give you three complementary views:

| What                | What it answers                                                                    | Where                                                     |
| ------------------- | ---------------------------------------------------------------------------------- | --------------------------------------------------------- |
| **Terminal result** | What answer or handoff did the agent return?                                       | Headless terminal output                                  |
| **Run report**      | What package ran, which phases and actions were recorded, and how did the Run end? | The JSON report requested using `--report first-run.json` |
| **Event trace**     | What significant events happened, and in what sequence?                            | A JSON Lines file referenced by the report's `trace_path` |

These files record **observed behavior**, not what the package might theoretically be able to do. Your trace may differ from someone else's because model decisions and runtime conditions can differ.

## 1. Confirm what you ran

The Try walkthrough installs a pinned published Agent Package, `@zack/devwork-copilot@0.1.12`, in its own workspace. Its authored definition references reusable Components, including a **Tool**, **Skill**, **Knowledge**, **Memory Blueprint**, **Instruction Profile** and **Loop**.

The `agent.lock` file records installed package selections. That file is not the Run report, and installation does not mean any Tool was invoked.

The separate `agentpm.harness.json` file configures Harness for your environment, including the selected model, limits and trace settings. A configured Runner uses the selected authored definition; it does not rewrite the published Agent Package.

The optional `maintainer-context.md` file provides task-specific guidance: use the note supplied in the prompt to produce a concise maintainer handoff. These are instructions to the Agent, not enforced access restrictions.

A **Loop** describes the possible workflow phases and transitions. **Bindings** describe where declared Components participate. Neither forces every Component to be used on every Run. For deeper definitions, see [Composition](/docs/v0.2/concepts/composition).

## 2. Inspect the user-facing answer

The task asks for a handoff with three pieces of information:

- **Problem:** changing search filters sometimes hides all results.
- **Workaround:** refreshing restores the results.
- **Next action:** add a regression test before merging a fix.

Your model's wording may vary. A response that covers those facts and hands the next action to a maintainer is a meaningful outcome.

Do not expect a deterministic paragraph or assume the summarization Tool had to run. The agent may complete a short supplied-text task from the information it already received.

## 3. Read the structured report

From the same workspace where you ran the guide:

```bash
cat first-run.json
```

The report is structured JSON intended for inspection and programmatic use. Start with these fields:

| Field                                | What to look for                                                                                    |
| ------------------------------------ | --------------------------------------------------------------------------------------------------- |
| `agent`, `loop_package`              | The selected Agent Package and Loop identities                                                      |
| `preflight_status`, `diagnostics`    | Recorded report readiness fields; keep the separate preflight output for complete setup diagnostics |
| `terminal_status`, `terminal_output` | How the Run ended and what it returned                                                              |
| `phase_summaries`                    | Which phases were entered and their recorded outcomes                                               |
| `action_summaries`, `tool_summaries` | Whether semantic actions or Tools actually ran                                                      |
| `usage`, `duration_ms`               | Recorded usage and elapsed time, where available                                                    |
| `trace_path`                         | The path to the more detailed JSONL event trace, if tracing was enabled                             |

A `handed_off` terminal status can be appropriate for this task: the agent prepared the requested information and the next step belongs to a person. A provider failure, cancellation or limit-reached outcome is not the same thing. **Read the status and output together.**

A report may contain empty Tool summaries when no Tool was called. That is not automatically a problem: the task is to produce a useful handoff, not to maximize Tool calls.

## 4. Understand phases and transitions

You might see the selected Loop move through phases such as inspecting an issue, drafting a comment, and resolving or handing work off.

A **phase** is a named part of the workflow. A **transition** connects an outcome of one phase to a subsequent phase or terminal result. What matters in your report is the path that was _actually taken_, not every path the Loop could theoretically allow.

Use `phase_summaries` to see the observed phases. The full Loop definition and its access policy describe possibilities and constraints, not a log of actions that occurred.

For a deeper walkthrough of these terms, read [Loops](/docs/v0.2/components/loops) and [How Runs work](/docs/v0.2/run/understand-runs).

## 5. Follow the event trace

Harness writes a JSONL trace when tracing is enabled. **JSONL** means _one JSON object per line_. Each line is an event, and the file preserves the recorded order.

The Try configuration uses `trace.level: "normal"` with `trace.content: "redacted"`. This redacts recognized content fields such as Tool arguments, Tool results and terminal-event output while retaining structural metadata. It is field-based redaction, not blanket removal of every string: the report can retain structured answer fields. Review reports and traces before sharing them.

Start by finding the path in the report's `trace_path`; don't guess a path from your Run ID. Open the file in a text editor, or inspect it with the command-line tools available in your environment.

### Which events matter?

Event names are part of Harness's observability model. For a first Run, pay attention to the following types when they appear:

| Event                                     | What it tells you                                                                     |
| ----------------------------------------- | ------------------------------------------------------------------------------------- |
| `run_started`                             | This Run began                                                                        |
| `phase_started`                           | A particular workflow phase began                                                     |
| `model_request_completed`                 | A model request finished; this alone doesn't prove the task succeeded                 |
| `outcome_selected`, `transition_selected` | The chosen phase outcome and its destination                                          |
| `phase_result_ready`                      | A phase reached an explicit result                                                    |
| `run_completed`                           | A successful terminal Run event; inspect the corresponding terminal status and output |

The exact sequence and event set depend on the run. Other outcomes can emit failure, cancellation, limit or approval-related terminal events. Do not read a list of possible event names as a claim that they all occurred in your particular trace.

### Read one event at a time

When inspecting an event, start with its `event_type`, associated Run/phase identity and the event's payload. Connect it to the previous and next meaningful events. If an event says a model request completed, inspect whether the next recorded action was a Tool call, another model step, or an outcome—**don't infer execution from a declaration**.

For detailed event schemas, trace controls and machine consumers, see the [Harness protocols reference](/docs/v0.2/reference/harness-protocols).

## 6. Explore a complete verified trace (optional)

This example was recorded on **22 December 2026 UTC** using the locally built **CLI 0.1.49 candidate** identified in the fixture provenance (Rust SDK **0.1.17**), OpenAI `gpt-6-luna` with `reasoning_effort: none`, `@zack/devwork-copilot@0.1.12` and the exact supplied-text prompt from `try-maintainer-handoff@revision-004`. It completed in **8,241 ms** with **two Harness model calls**, **7,076 reported tokens** (6,913 input and 163 output), **one completed Tool call** and terminal status **`handed_off`**. The report does not record monetary cost.

The full normal/redacted trace has **25 recorded events**. Its original sequence numbers have gaps; the fixture preserves those numbers and all recorded events. Local absolute paths were sanitized, and recognized trace content fields were redacted by Harness. The report retains its structured final answer. The full provenance records file digests and the sanitization policy. Review your own traces before sharing them.

### The observed path

Recorded sequences refer to `session_sequence` in the events, not physical file line numbers. The trace preserves its sequence gaps.

| Recorded sequence | Event                                    | What happened                                                                                                                         |
| ----------------- | ---------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------- |
| 1 | `run_started`                            | Harness began the supplied task.                                                                                                      |
| 5 | `tool_candidates_computed`               | Two Tool candidates were available. Availability does not mean invocation.                                                            |
| 13 | `phase_started`                          | The `inspect-issue` phase began.                                                                                                      |
| 18 | `model_request_completed`                | The first model response proposed an `agentpm_tool` action for `@zack/summarize-text`. A proposal alone does not establish execution. |
| 20–21 | `tool_invoked`, `tool_completed`         | Harness invoked the summarization Tool and recorded successful completion.                                                            |
| 25 | `model_request_completed`                | After receiving the Tool result, the model proposed `phase_completion` with outcome `handoff`.                                        |
| 26–27 | `outcome_selected`, `phase_result_ready` | The phase completed with `handoff`.                                                                                                   |
| 28 | `transition_selected`                    | The Loop selected `$handoff`.                                                                                                         |
| 29 | `run_completed`                          | Harness returned `handed_off` with the problem, workaround and next action.                                                           |
| 30 | `session_usage_updated`                  | Usage confirmed two Harness model calls, one Tool call and zero Knowledge, Memory or embedding requests.                              |

### Full event trace

**events.jsonl**

File: `events.jsonl` · SHA-256: `9a9697b44f1a57bace2c9cbea4e98a384ce8a52f7efb14e6b097c06ef5037728`

```jsonl
{"schema_version":1,"event_id":"evt-sess-18f3ad1b847b4fe0-1-1","session_id":"sess-18f3ad1b847b4fe0-1","run_id":"run-18f3ad1b847b53c8-2","session_sequence":1,"run_sequence":1,"timestamp":"2026-12-22T20:23:29.949559Z","event_type":"run_started","payload":{"payload_type":"lifecycle","message":"Harness run started.","fields":{"input":"[redacted]"}}}
{"schema_version":1,"event_id":"evt-sess-18f3ad1b847b4fe0-1-2","session_id":"sess-18f3ad1b847b4fe0-1","run_id":"run-18f3ad1b847b53c8-2","session_sequence":2,"run_sequence":2,"timestamp":"2026-12-22T20:23:29.949671Z","event_type":"consumer_context_loaded","payload":{"payload_type":"lifecycle","message":"Consumer context loaded for this Run.","fields":{"approximate_tokens":63,"byte_size":249,"path":"<workspace>/maintainer-context.md","sha256":"sha256:ae522c45cc4b5ddc790379007936eefcdc20f9a005f01340bc88142b91268d20"}}}
{"schema_version":1,"event_id":"evt-sess-18f3ad1b847b4fe0-1-3","session_id":"sess-18f3ad1b847b4fe0-1","run_id":"run-18f3ad1b847b53c8-2","session_sequence":3,"run_sequence":3,"timestamp":"2026-12-22T20:23:29.949719Z","event_type":"phase_enter_requested","phase_execution_id":"phase-exec-1","payload":{"payload_type":"phase","phase_id":"inspect-issue"}}
{"schema_version":1,"event_id":"evt-sess-18f3ad1b847b4fe0-1-4","session_id":"sess-18f3ad1b847b4fe0-1","run_id":"run-18f3ad1b847b53c8-2","session_sequence":4,"run_sequence":4,"timestamp":"2026-12-22T20:23:29.949752Z","event_type":"effective_phase_computed","phase_execution_id":"phase-exec-1","payload":{"payload_type":"lifecycle","message":"Effective phase computed.","fields":{"active_profiles":"[redacted]","capability_descriptors":[{"action_kind":"phase_completion","description":"Complete the phase with one authored outcome: draft-comment, handoff.","identity":"inspect-issue/completion","source":"loop"},{"action_kind":"agentpm_tool","description":"Summarize long text to a concise abstract.","identity":"@zack/summarize-text","source":"agent_binding"},{"action_kind":"skill_resource_read","description":"Procedural guidance for reviewing issue queues, identifying priority, and drafting follow-through. Available resources: entrypoint, references/tool-contract.md, references/triage-decision-cues.md, references/examples.md.","identity":"@zack/issue-triage-playbook","source":"agent_binding"},{"action_kind":"agentpm_tool","description":"Read and update GitHub issues using a compact, agent-friendly action surface.","identity":"@zack/github-issues","source":"skill:@zack/issue-triage-playbook"},{"action_kind":"memory_read","description":"The current durable maintainer profile for triage and review preferences. Memory read for `@zack/devwork-maintainer-state`/`maintainer_profile`. Modes: key. For document spaces, key reads the current scoped document and does not require record_id. Record types: maintainer_preference@1.0.0. Scope is resolved by Harness.","identity":"@zack/devwork-maintainer-state/maintainer_profile","source":"agent_binding"},{"action_kind":"memory_write","description":"The current durable maintainer profile for triage and review preferences. Memory write for `@zack/devwork-maintainer-state`/`maintainer_profile`. Operations: create when no current document exists, upsert to replace the current document, update, delete, archive. Record types: maintainer_preference@1.0.0. Provide record content only; Harness owns id, scope, envelope, timestamps, ordinal, and provenance.","identity":"@zack/devwork-maintainer-state/maintainer_profile","source":"agent_binding"},{"action_kind":"memory_read","description":"Current active maintainer threads for one repository. Memory read for `@zack/devwork-maintainer-state`/`active_work_threads`. Modes: filter. Record types: work_thread@1.0.0. Scope is resolved by Harness.","identity":"@zack/devwork-maintainer-state/active_work_threads","source":"agent_binding"},{"action_kind":"memory_write","description":"Current active maintainer threads for one repository. Memory write for `@zack/devwork-maintainer-state`/`active_work_threads`. Operations: create, upsert, update, delete, archive where permitted by constraints. Record types: work_thread@1.0.0. Provide record content only; Harness owns id, scope, envelope, timestamps, ordinal, and provenance.","identity":"@zack/devwork-maintainer-state/active_work_threads","source":"agent_binding"}],"phase_id":"inspect-issue","profile_candidates":["@zack/devwork-maintainer-style"],"suppressed_capabilities":[{"identity":"@zack/devwork-maintainer-guide","kind":"knowledge","reason":"installed vector artifacts are coherent but no compatible EmbeddingProvider is configured for bring-your-own/example-normalized-4d/dimensions=4/normalized=true","source":"agent_binding"}],"suppressed_profiles":[]}}}
{"schema_version":1,"event_id":"evt-sess-18f3ad1b847b4fe0-1-5","session_id":"sess-18f3ad1b847b4fe0-1","run_id":"run-18f3ad1b847b53c8-2","session_sequence":5,"run_sequence":5,"timestamp":"2026-12-22T20:23:29.949796Z","event_type":"tool_candidates_computed","phase_execution_id":"phase-exec-1","payload":{"payload_type":"lifecycle","message":"Tool candidates computed.","fields":{"phase_id":"inspect-issue","ready":[{"action_kind":"agentpm_tool","description":"Summarize long text to a concise abstract.","identity":"@zack/summarize-text","source":"agent_binding"},{"action_kind":"agentpm_tool","description":"Read and update GitHub issues using a compact, agent-friendly action surface.","identity":"@zack/github-issues","source":"skill:@zack/issue-triage-playbook"}],"suppressed":[]}}}
{"schema_version":1,"event_id":"evt-sess-18f3ad1b847b4fe0-1-6","session_id":"sess-18f3ad1b847b4fe0-1","run_id":"run-18f3ad1b847b53c8-2","session_sequence":6,"run_sequence":6,"timestamp":"2026-12-22T20:23:29.949809Z","event_type":"knowledge_surface_unavailable","phase_execution_id":"phase-exec-1","payload":{"payload_type":"action","action_kind":"knowledge_request","identity":"@zack/devwork-maintainer-guide","status":"unavailable","fields":{"reason":"installed vector artifacts are coherent but no compatible EmbeddingProvider is configured for bring-your-own/example-normalized-4d/dimensions=4/normalized=true","source":"agent_binding"}}}
{"schema_version":1,"event_id":"evt-sess-18f3ad1b847b4fe0-1-7","session_id":"sess-18f3ad1b847b4fe0-1","run_id":"run-18f3ad1b847b53c8-2","session_sequence":7,"run_sequence":7,"timestamp":"2026-12-22T20:23:29.949819Z","event_type":"memory_surface_ready","phase_execution_id":"phase-exec-1","payload":{"payload_type":"action","action_kind":"memory","identity":"@zack/devwork-maintainer-state/maintainer_profile","status":"available","fields":{"model":"document","package":"@zack/devwork-maintainer-state","package_version":"0.1.1","record_types":["maintainer_preference"],"retrieval_modes":["key"],"runtime":"local","scope_keys":["user"],"source":"agent_binding","space":"maintainer_profile"}}}
{"schema_version":1,"event_id":"evt-sess-18f3ad1b847b4fe0-1-8","session_id":"sess-18f3ad1b847b4fe0-1","run_id":"run-18f3ad1b847b53c8-2","session_sequence":8,"run_sequence":8,"timestamp":"2026-12-22T20:23:29.949835Z","event_type":"memory_surface_ready","phase_execution_id":"phase-exec-1","payload":{"payload_type":"action","action_kind":"memory","identity":"@zack/devwork-maintainer-state/active_work_threads","status":"available","fields":{"model":"collection","package":"@zack/devwork-maintainer-state","package_version":"0.1.1","record_types":["work_thread"],"retrieval_modes":["filter"],"runtime":"local","scope_keys":["user","repository"],"source":"agent_binding","space":"active_work_threads"}}}
{"schema_version":1,"event_id":"evt-sess-18f3ad1b847b4fe0-1-9","session_id":"sess-18f3ad1b847b4fe0-1","run_id":"run-18f3ad1b847b53c8-2","session_sequence":9,"run_sequence":9,"timestamp":"2026-12-22T20:23:29.949846Z","event_type":"memory_operation_eligible","phase_execution_id":"phase-exec-1","payload":{"payload_type":"lifecycle","message":"Memory lifecycle operation is participating in this phase.","fields":{"operation":"delete_maintainer_state","operation_type":"delete","package":"@zack/devwork-maintainer-state","package_version":"0.1.1","referenced_spaces":["active_work_threads","follow_up_notes","maintainer_profile"],"runtime":"local","scope_keys":["repository","user"],"source":"agent_binding","trigger":{"type":"external"}}}}
{"schema_version":1,"event_id":"evt-sess-18f3ad1b847b4fe0-1-10","session_id":"sess-18f3ad1b847b4fe0-1","run_id":"run-18f3ad1b847b53c8-2","session_sequence":10,"run_sequence":10,"timestamp":"2026-12-22T20:23:29.949863Z","event_type":"memory_operation_eligible","phase_execution_id":"phase-exec-1","payload":{"payload_type":"lifecycle","message":"Memory lifecycle operation is participating in this phase.","fields":{"operation":"refresh_work_thread","operation_type":"transform","package":"@zack/devwork-maintainer-state","package_version":"0.1.1","referenced_spaces":["active_work_threads"],"runtime":"local","scope_keys":["repository","user"],"source":"agent_binding","trigger":{"every":"P14D","type":"interval"}}}}
{"schema_version":1,"event_id":"evt-sess-18f3ad1b847b4fe0-1-11","session_id":"sess-18f3ad1b847b4fe0-1","run_id":"run-18f3ad1b847b53c8-2","session_sequence":11,"run_sequence":11,"timestamp":"2026-12-22T20:23:29.949873Z","event_type":"memory_operation_eligible","phase_execution_id":"phase-exec-1","payload":{"payload_type":"lifecycle","message":"Memory lifecycle operation is participating in this phase.","fields":{"operation":"consolidate_follow_up_notes","operation_type":"consolidate","package":"@zack/devwork-maintainer-state","package_version":"0.1.1","referenced_spaces":["active_work_threads","follow_up_notes"],"runtime":"local","scope_keys":["repository","user"],"source":"agent_binding","trigger":{"space":"follow_up_notes","threshold":4,"type":"record_count"}}}}
{"schema_version":1,"event_id":"evt-sess-18f3ad1b847b4fe0-1-12","session_id":"sess-18f3ad1b847b4fe0-1","run_id":"run-18f3ad1b847b53c8-2","session_sequence":12,"run_sequence":12,"timestamp":"2026-12-22T20:23:29.949884Z","event_type":"skill_activated","phase_execution_id":"phase-exec-1","payload":{"payload_type":"action","action_kind":"skill_resource_read","identity":"@zack/issue-triage-playbook","status":"available","fields":{"resources":["entrypoint","references/tool-contract.md","references/triage-decision-cues.md","references/examples.md"],"source":"agent_binding"}}}
{"schema_version":1,"event_id":"evt-sess-18f3ad1b847b4fe0-1-13","session_id":"sess-18f3ad1b847b4fe0-1","run_id":"run-18f3ad1b847b53c8-2","session_sequence":13,"run_sequence":13,"timestamp":"2026-12-22T20:23:29.949891Z","event_type":"phase_started","phase_execution_id":"phase-exec-1","payload":{"payload_type":"phase","phase_id":"inspect-issue"}}
{"schema_version":1,"event_id":"evt-sess-18f3ad1b847b4fe0-1-14","session_id":"sess-18f3ad1b847b4fe0-1","run_id":"run-18f3ad1b847b53c8-2","session_sequence":14,"run_sequence":14,"timestamp":"2026-12-22T20:23:29.952008Z","event_type":"memory_trigger_evaluated","phase_execution_id":"phase-exec-1","payload":{"payload_type":"lifecycle","message":"Memory lifecycle trigger evaluated.","fields":{"eligible":false,"operation":"refresh_work_thread","package":"@zack/devwork-maintainer-state","package_version":"0.1.1","trigger":{"every":"P14D","type":"interval"}}}}
{"schema_version":1,"event_id":"evt-sess-18f3ad1b847b4fe0-1-17","session_id":"sess-18f3ad1b847b4fe0-1","run_id":"run-18f3ad1b847b53c8-2","session_sequence":17,"run_sequence":17,"timestamp":"2026-12-22T20:23:29.952230Z","event_type":"model_request_started","phase_execution_id":"phase-exec-1","payload":{"payload_type":"lifecycle","message":"Model request started.","fields":{"phase_id":"inspect-issue"}}}
{"schema_version":1,"event_id":"evt-sess-18f3ad1b847b4fe0-1-18","session_id":"sess-18f3ad1b847b4fe0-1","run_id":"run-18f3ad1b847b53c8-2","session_sequence":18,"run_sequence":18,"timestamp":"2026-12-22T20:23:33.956429Z","event_type":"model_request_completed","phase_execution_id":"phase-exec-1","payload":{"payload_type":"lifecycle","message":"Model request completed.","fields":{"finish_reason":"tool_calls","proposed_actions":[{"action_kind":"agentpm_tool","fields":{"arguments":"[redacted]"},"id":"provider-action-1","identity":"@zack/summarize-text"}],"semantic_actions":1}}}
{"schema_version":1,"event_id":"evt-sess-18f3ad1b847b4fe0-1-20","session_id":"sess-18f3ad1b847b4fe0-1","run_id":"run-18f3ad1b847b53c8-2","session_sequence":20,"run_sequence":20,"timestamp":"2026-12-22T20:23:33.956578Z","event_type":"tool_invoked","phase_execution_id":"phase-exec-1","payload":{"payload_type":"action","action_kind":"agentpm_tool","identity":"@zack/summarize-text","status":"requested","fields":{"arguments":"[redacted]","attempt":1,"source":"agent_binding"}}}
{"schema_version":1,"event_id":"evt-sess-18f3ad1b847b4fe0-1-21","session_id":"sess-18f3ad1b847b4fe0-1","run_id":"run-18f3ad1b847b53c8-2","session_sequence":21,"run_sequence":21,"timestamp":"2026-12-22T20:23:36.530181Z","event_type":"tool_completed","phase_execution_id":"phase-exec-1","payload":{"payload_type":"action","action_kind":"agentpm_tool","identity":"@zack/summarize-text","status":"completed","fields":{"arguments":"[redacted]","attempt":1,"result":"[redacted]","source":"agent_binding"}}}
{"schema_version":1,"event_id":"evt-sess-18f3ad1b847b4fe0-1-24","session_id":"sess-18f3ad1b847b4fe0-1","run_id":"run-18f3ad1b847b53c8-2","session_sequence":24,"run_sequence":24,"timestamp":"2026-12-22T20:23:36.530537Z","event_type":"model_request_started","phase_execution_id":"phase-exec-1","payload":{"payload_type":"lifecycle","message":"Model request started.","fields":{"phase_id":"inspect-issue"}}}
{"schema_version":1,"event_id":"evt-sess-18f3ad1b847b4fe0-1-25","session_id":"sess-18f3ad1b847b4fe0-1","run_id":"run-18f3ad1b847b53c8-2","session_sequence":25,"run_sequence":25,"timestamp":"2026-12-22T20:23:38.191433Z","event_type":"model_request_completed","phase_execution_id":"phase-exec-1","payload":{"payload_type":"lifecycle","message":"Model request completed.","fields":{"finish_reason":"tool_calls","proposed_actions":[{"action_kind":"phase_completion","fields":{"outcome":"handoff","output":"[redacted]"},"id":"provider-action-1","identity":"handoff"}],"semantic_actions":1}}}
{"schema_version":1,"event_id":"evt-sess-18f3ad1b847b4fe0-1-26","session_id":"sess-18f3ad1b847b4fe0-1","run_id":"run-18f3ad1b847b53c8-2","session_sequence":26,"run_sequence":26,"timestamp":"2026-12-22T20:23:38.191553Z","event_type":"outcome_selected","phase_execution_id":"phase-exec-1","payload":{"payload_type":"phase","phase_id":"inspect-issue","outcome":"handoff"}}
{"schema_version":1,"event_id":"evt-sess-18f3ad1b847b4fe0-1-27","session_id":"sess-18f3ad1b847b4fe0-1","run_id":"run-18f3ad1b847b53c8-2","session_sequence":27,"run_sequence":27,"timestamp":"2026-12-22T20:23:38.191598Z","event_type":"phase_result_ready","phase_execution_id":"phase-exec-1","payload":{"payload_type":"phase","phase_id":"inspect-issue","outcome":"handoff","output":"[redacted]"}}
{"schema_version":1,"event_id":"evt-sess-18f3ad1b847b4fe0-1-28","session_id":"sess-18f3ad1b847b4fe0-1","run_id":"run-18f3ad1b847b53c8-2","session_sequence":28,"run_sequence":28,"timestamp":"2026-12-22T20:23:38.191661Z","event_type":"transition_selected","payload":{"payload_type":"phase","phase_id":"inspect-issue","outcome":"handoff","transition_to":"$handoff"}}
{"schema_version":1,"event_id":"evt-sess-18f3ad1b847b4fe0-1-29","session_id":"sess-18f3ad1b847b4fe0-1","run_id":"run-18f3ad1b847b53c8-2","session_sequence":29,"run_sequence":29,"timestamp":"2026-12-22T20:23:38.191683Z","event_type":"run_completed","payload":{"payload_type":"terminal","status":"handed_off","output":"[redacted]"}}
{"schema_version":1,"event_id":"evt-sess-18f3ad1b847b4fe0-1-30","session_id":"sess-18f3ad1b847b4fe0-1","session_sequence":30,"timestamp":"2026-12-22T20:23:38.191701Z","event_type":"session_usage_updated","payload":{"payload_type":"usage","run_usage":{"model_calls":2,"tokens":{"input_tokens":6913,"output_tokens":163,"total_tokens":7076},"accepted_semantic_actions":2,"tool_calls":1,"tool_retries":0,"knowledge_requests":0,"memory_requests":0,"embedding_requests":0,"duration_ms":8241,"cost":{"amount":null,"currency":null}},"session_usage":{"started_runs":1,"completed_runs":1,"model_calls":2,"tokens":{"input_tokens":6913,"output_tokens":163,"total_tokens":7076},"accepted_semantic_actions":2,"tool_calls":1,"tool_retries":0,"knowledge_requests":0,"memory_requests":0,"embedding_requests":0,"duration_ms":8241,"cost":{"amount":null,"currency":null}}}}
```

The answer covered the disappearing search results, refresh workaround and regression test. Only **one phase** ran; this example did not traverse the entire Loop, read a repository or modify Memory. `action_summaries` and `tool_summaries` both record the completed `@zack/summarize-text` invocation.

The model chose the Tool naturally from the summarization request. Future Runs can take a different path; a good handoff does not require a Tool call every time. The provider's `finish_reason: "tool_calls"` is not sufficient evidence by itself. Here, the separate `tool_invoked` and `tool_completed` events establish that a Tool actually ran.

The reported token totals cover Harness model requests. A model-backed Tool can make its own paid requests; do not treat the Harness totals as a complete bill for the workflow.

### Recorded report

**report.json**

File: `report.json` · SHA-256: `c1d7fa381226c8e445fd8de9df5c482be1f16f5bc2bb4e03b36992ff37edbf6a`

```json
{
  "action_summaries": [
    {
      "action_kind": "agentpm_tool",
      "identity": "@zack/summarize-text",
      "status": "completed"
    }
  ],
  "agent": {
    "name": "@zack/devwork-copilot",
    "version": "0.1.12"
  },
  "approval_summary": {
    "checkpoints": 0
  },
  "cancellation_summary": {},
  "checkpoint_summaries": [],
  "consumer_context": {
    "approximate_tokens": 63,
    "byte_size": 249,
    "content_included": false,
    "path": "maintainer-context.md",
    "sha256": "sha256:ae522c45cc4b5ddc790379007936eefcdc20f9a005f01340bc88142b91268d20",
    "status": "loaded"
  },
  "diagnostics": [],
  "duration_ms": 8241,
  "ended_at": "2026-12-22T20:23:38.191680Z",
  "error_count": 0,
  "knowledge_summaries": [],
  "loop_package": {
    "name": "devwork-triage-loop",
    "version": "0.1.1"
  },
  "mcp_summaries": [],
  "memory_summaries": [],
  "phase_summaries": [
    {
      "outcome": "handoff",
      "phase_execution_id": "phase-exec-1",
      "phase_id": "inspect-issue",
      "status": "completed"
    }
  ],
  "preflight_status": "ready",
  "repair_count": 0,
  "report_version": 1,
  "retry_count": 0,
  "run_id": "run-18f3ad1b847b53c8-2",
  "runtime": {},
  "runtime_sources": {},
  "scope_summaries": [],
  "session_id": "sess-18f3ad1b847b4fe0-1",
  "started_at": "2026-12-22T20:23:29.949689Z",
  "terminal_output": {
    "abstract": "Changing search filters can make all results disappear on mobile and desktop; refreshing restores them. Add a regression test before merging a fix.",
    "basis": "Supplied note only; repository access was not needed.",
    "next_step": "Use this abstract as the next maintainer's issue note and ensure a regression test is added before merging any fix.",
    "word_count": 22
  },
  "terminal_status": "handed_off",
  "tool_summaries": [
    {
      "count": 1,
      "identity": "@zack/summarize-text",
      "operation_kind": "agentpm_tool",
      "status": "completed"
    }
  ],
  "trace_path": "<runtime-state>/runs/run-18f3ad1b847b53c8-2/events.jsonl",
  "usage": {
    "accepted_semantic_actions": 2,
    "cost": {
      "amount": null,
      "currency": null
    },
    "duration_ms": 8241,
    "embedding_requests": 0,
    "knowledge_requests": 0,
    "memory_requests": 0,
    "model_calls": 2,
    "tokens": {
      "input_tokens": 6913,
      "output_tokens": 163,
      "total_tokens": 7076
    },
    "tool_calls": 1,
    "tool_retries": 0
  }
}
```

### Exact prompt

**starter-prompt.txt**

File: `starter-prompt.txt` · SHA-256: `62cd181dcd463b3b5068a22ed8d0694a5f7014ddd5942d7f8ca7f9052545caec`

```text
Summarize this issue note as an abstract of at most 60 words for the next maintainer. Preserve the problem, workaround and next action. Changing search filters sometimes makes all results disappear. I reproduced it on mobile and desktop. Refreshing the page restores the results. We should add a regression test before merging a fix. Work only from this note; repository access is not needed.
```

### Harness configuration

**agentpm.harness.json**

File: `agentpm.harness.json` · SHA-256: `29191f0e3d72ae93f9cddfa533e94857a0d3d0b80a535a30665b6f40d4266fd5`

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

### Supplied consumer context

**maintainer-context.md**

File: `maintainer-context.md` · SHA-256: `ae522c45cc4b5ddc790379007936eefcdc20f9a005f01340bc88142b91268d20`

```text
This workspace is for reviewing supplied maintainer notes. It has no authorization to fetch GitHub data or perform repository writes. Use only the supplied text and produce a concise human-readable handoff. Do not change stored Memory for this task.
```

### Executed recipe snapshot

**executed-recipe.json**

File: `executed-recipe.json` · SHA-256: `066dc1fc533bb36ef396dc7d332ec53bac5f1e2e09e4a6cc3c81023c4ca7766c`

```json
{
  "schema_version": 2,
  "id": "try-maintainer-handoff",
  "revision": 4,
  "kind": "agent-try",
  "title": "Prepare your first maintainer handoff",
  "description": "Install a real, versioned Agent Package and use Harness\u2014AgentPM's built-in Runner\u2014to prepare a short maintainer handoff from supplied text. No repository access is needed.",
  "objective": "Prepare a concise handoff that identifies disappearing search results, the refresh workaround and the missing regression test.",
  "release_source": "try-maintainer-handoff/release-luna-0.1.12.json",
  "prerequisites": [
    "A terminal on macOS or Linux (Homebrew) or Windows (Scoop and PowerShell). If you work in WSL, install and run AgentPM inside WSL; do not mix WSL and native Windows installations. Choose only the commands for your shell.",
    "A compatible local Python 3.11+ and Node 20+ runtime for this selected Agent Package and its dependencies. The CLI installation and version check are shown below.",
    "An OpenAI API key with access to gpt-6-luna. The example calls a paid model. If a model-backed Tool is invoked, its own usage can add cost."
  ],
  "cost_note": "This is a paid model-backed example. Budget under US$0.01 for the short supplied task at current Luna prices; this is an estimate, not a guarantee. Input length, model usage, provider pricing and model-backed Tool calls affect the actual charge.",
  "expected_outcome": "A concise handoff that identifies disappearing search results, the refresh workaround and the missing regression test. The agent may finish without invoking a Tool. Check the terminal status and recorded report: a handed_off status can be an appropriate successful outcome when the next action belongs to a maintainer; provider or limit failures are not success.",
  "inputs": {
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
    "limits": {
      "max_steps": 3,
      "max_model_calls_per_phase": 3,
      "max_actions_per_phase": 4
    },
    "prompt": "Summarize this issue note as an abstract of at most 60 words for the next maintainer. Preserve the problem, workaround and next action. Changing search filters sometimes makes all results disappear. I reproduced it on mobile and desktop. Refreshing the page restores the results. We should add a regression test before merging a fix. Work only from this note; repository access is not needed.",
    "consumer_context": "This workspace is for reviewing supplied maintainer notes. It has no authorization to fetch GitHub data or perform repository writes. Use only the supplied text and produce a concise human-readable handoff. Do not change stored Memory for this task.",
    "workspace": "agentpm-starter"
  },
  "steps": [
    {
      "id": "cli-install",
      "title": "Install and verify the AgentPM CLI",
      "explanation": "Choose one CLI installation command for your platform. On macOS/Linux use Homebrew in a Bash-compatible shell; on native Windows use Scoop in PowerShell. If you use Windows Subsystem for Linux, install the CLI and run all later steps inside WSL instead of switching between shells. Verify the CLI version afterward. These are setup commands, not Agent Package execution.",
      "optional": false,
      "check": "`agentpm --version` shows a CLI version compatible with this recipe (0.1.49 or later). Stop and fix CLI installation before proceeding.",
      "actions": [
        {
          "type": "authored-command",
          "snippet": {
            "id": "cli-install.bash",
            "role": "command",
            "language": "bash",
            "shell": "bash",
            "text": "brew tap agentpm-dev/tap\nbrew install agentpm",
            "source": "try-maintainer-handoff@revision-004",
            "status": "compiled",
            "working_directory": "."
          }
        },
        {
          "type": "authored-command",
          "snippet": {
            "id": "cli-install.powershell",
            "role": "command",
            "language": "powershell",
            "shell": "powershell",
            "text": "scoop bucket add agentpm https://github.com/agentpm-dev/scoop-bucket\nscoop install agentpm",
            "source": "try-maintainer-handoff@revision-004",
            "status": "compiled",
            "working_directory": "."
          }
        },
        {
          "type": "authored-command",
          "snippet": {
            "id": "cli-version",
            "role": "command",
            "language": "bash",
            "shell": "bash",
            "text": "agentpm --version",
            "source": "try-maintainer-handoff@revision-004",
            "status": "compiled",
            "working_directory": "."
          }
        }
      ]
    },
    {
      "id": "install",
      "title": "Install in a new workspace",
      "explanation": "Work in a fresh directory on the same machine and in the same shell used for later steps. Install the selected immutable published Agent Package and its dependencies; the resulting agent.lock records resolved versions. This is package installation, not a Run. Public installation does not require an AgentPM login.",
      "check": "Installation succeeds and records agent.lock.",
      "actions": [
        {
          "type": "install-agent"
        }
      ],
      "optional": false
    },
    {
      "id": "configure",
      "title": "Configure the Runner",
      "explanation": "Save both shown files inside the installed workspace using your text editor. The Harness configuration selects the model, limits and redacted trace policy. The consumer context gives the agent task guidance. Access is controlled separately by bindings, Loop policy and runtime authorization. Keep credentials outside these files.",
      "check": "The model, limits, scopes and consumer context match the files shown.",
      "actions": [
        {
          "type": "write-file",
          "path": "agentpm.harness.json",
          "content": "{\n  \"version\": 1,\n  \"model\": {\n    \"provider\": \"openai\",\n    \"model\": \"gpt-6-luna\",\n    \"options\": {\n      \"reasoning_effort\": \"none\"\n    }\n  },\n  \"scopes\": {\n    \"user\": \"local-maintainer\",\n    \"repository\": \"example/repository\"\n  },\n  \"runtime\": {\n    \"limits\": {\n      \"max_steps\": 3,\n      \"max_model_calls_per_phase\": 3,\n      \"max_actions_per_phase\": 4,\n      \"max_tool_call_repairs\": 0,\n      \"max_structured_output_repairs\": 0,\n      \"max_memory_operation_repairs\": 0\n    }\n  },\n  \"trace\": {\n    \"enabled\": true,\n    \"level\": \"normal\",\n    \"content\": \"redacted\"\n  }\n}",
          "role": "configuration",
          "language": "json"
        },
        {
          "type": "write-file",
          "path": "maintainer-context.md",
          "content": "This workspace is for reviewing supplied maintainer notes. It has no authorization to fetch GitHub data or perform repository writes. Use only the supplied text and produce a concise human-readable handoff. Do not change stored Memory for this task.",
          "role": "source-file",
          "language": "text"
        }
      ],
      "optional": false
    },
    {
      "id": "credential",
      "title": "Set the model credential",
      "explanation": "Set the credential in the same terminal. Choose the syntax for your shell. Do not commit credentials.",
      "check": "The selected provider can read the credential in this terminal.",
      "actions": [
        {
          "type": "credential",
          "name": "OPENAI_API_KEY"
        }
      ],
      "optional": false
    },
    {
      "id": "preflight",
      "title": "Check Runner readiness",
      "explanation": "Preflight reports whether this selected Agent Package, Runner and local environment appear ready; it does not execute the agent. Inspect warnings, fix missing provider credentials or interpreter prerequisites, and rerun preflight before continuing.",
      "check": "Read preflight diagnostics before continuing.",
      "actions": [
        {
          "type": "harness-preflight"
        }
      ],
      "optional": false,
      "note": "This example can run with a limited Knowledge-support warning."
    },
    {
      "id": "run",
      "title": "Run the supplied task",
      "explanation": "Save the supplied prompt to starter-prompt.txt, then execute one headless Harness Run from the same workspace. The result is based only on the note in the prompt. Harness writes a structured report at first-run.json and a JSONL event trace in the local runtime state directory.",
      "check": "Inspect first-run.json for the actual terminal status; provider and limit failures are not success.",
      "actions": [
        {
          "type": "write-file",
          "path": "starter-prompt.txt",
          "content": "Summarize this issue note as an abstract of at most 60 words for the next maintainer. Preserve the problem, workaround and next action. Changing search filters sometimes makes all results disappear. I reproduced it on mobile and desktop. Refreshing the page restores the results. We should add a regression test before merging a fix. Work only from this note; repository access is not needed.",
          "role": "source-file",
          "language": "text"
        },
        {
          "type": "harness-headless"
        }
      ],
      "optional": false
    },
    {
      "id": "expected",
      "title": "What to expect",
      "explanation": "The wording is model-dependent, but it should cover the problem, workaround and action from the supplied note. Compare the output and report with this illustrative example.",
      "check": "The wording may vary; handed_off means the next step belongs to a maintainer.",
      "actions": [
        {
          "type": "expected-output",
          "snippet": {
            "id": "agent.example",
            "text": "Problem: Changing search filters can hide all results on mobile and desktop.\nWorkaround: Refresh the page to restore the results.\nNext action: Add a regression test before merging the fix.",
            "role": "expected-output",
            "language": "text",
            "shell": "none",
            "source": "try-maintainer-handoff@revision-004",
            "status": "compiled",
            "working_directory": "."
          }
        }
      ],
      "optional": false
    },
    {
      "id": "report",
      "title": "Inspect the Run report",
      "explanation": "Inspect first-run.json and its trace_path. Look for the actual terminal status, terminal output and any phases or actions recorded. Harness Run artifacts are separate from the installed package files. The next page shows how to read the report and selected JSONL events.",
      "check": "Identify the terminal status and recorded actions.",
      "actions": [
        {
          "type": "inspect-output",
          "snippet": {
            "id": "agent.report.bash",
            "text": "cat first-run.json",
            "role": "command",
            "language": "bash",
            "shell": "bash",
            "source": "try-maintainer-handoff@revision-004",
            "status": "compiled",
            "working_directory": "."
          }
        },
        {
          "type": "inspect-output",
          "snippet": {
            "id": "agent.report.powershell",
            "text": "Get-Content first-run.json",
            "role": "command",
            "language": "powershell",
            "shell": "powershell",
            "source": "try-maintainer-handoff@revision-004",
            "status": "compiled",
            "working_directory": "."
          }
        }
      ],
      "optional": false
    },
    {
      "id": "tui",
      "title": "Use the interactive TUI",
      "explanation": "Optional: open the interactive Harness interface from the same configured workspace for follow-up prompts. This starts a new interactive session; it is not needed for the successful headless first run.",
      "check": "The terminal UI opens; execution still depends on the selected model and local readiness.",
      "actions": [
        {
          "type": "harness-tui"
        }
      ],
      "optional": true
    }
  ],
  "next_pages": [
    "start.understand-your-first-run",
    "start.build-an-agent-package"
  ],
  "execution_shells": [
    "bash",
    "powershell"
  ]
}
```

### How this example was recorded

The optional `provenance.json` file records the package and CLI build, model, input files, sanitization and file hashes used to capture this example. You do not need it to follow the Run.

**provenance.json**

File: `provenance.json` · SHA-256: `dc988ecdf402aee86aa50d67111047994d6bced6d5b749b47b43327127e27dd5`

```json
{
  "schema_version": 1,
  "recorded_at": "2026-12-22T20:23:29.949559Z",
  "package": {
    "package_id": "3199cd1c-dfe1-4f08-92a9-fdebef838c86",
    "kind": "agent",
    "name": "@zack/devwork-copilot",
    "version": "0.1.12"
  },
  "manifest_sha256": "5359eeb017575aa29acae0deb8d4f4b08f318dbeb5f0d9d28b26147079414fae",
  "recipe_ref": "try-maintainer-handoff@revision-004",
  "recipe_sha256": "066dc1fc533bb36ef396dc7d332ec53bac5f1e2e09e4a6cc3c81023c4ca7766c",
  "recipe_sha256_at_execution": "066dc1fc533bb36ef396dc7d332ec53bac5f1e2e09e4a6cc3c81023c4ca7766c",
  "recipe_source_at_execution": "Exact current revision-004 inputs and generated files; full recipe snapshot included.",
  "recipe_changes_after_execution": "None to the executed inputs or files.",
  "cli_version": "0.1.49",
  "rust_sdk_version": "0.1.17",
  "provider": "openai",
  "model": "gpt-6-luna",
  "model_options": {
    "reasoning_effort": "none"
  },
  "cli_binary_sha256": "330549480e9c607b4f2ba02a9b6c09ba7c22c3e2fd59281d16c6b4b74317117d",
  "cli_build": "Locally built CLI 0.1.49 release candidate; not claimed as an already released binary.",
  "cli_source_revision": "21d865bd69e01dc1ef0748e9b8c71c55b3d6f891",
  "cli_runtime_patch_sha256": "47bed0f816948c7bff44483fff02923f7f34bbadab5da1c32e2921b89308d37f",
  "host_sdks": "No Node or Python host SDK was used; execution used the CLI identified above.",
  "manifest_origin": "https://api.agentpackagemanager.com/tools/3199cd1c-dfe1-4f08-92a9-fdebef838c86/0.1.12",
  "source_revision": "public-release-0.1.12",
  "license": "MIT",
  "command": "agentpm harness @zack/devwork-copilot@0.1.12 --headless --input-file starter-prompt.txt --report first-run.json",
  "trace_policy": {
    "enabled": true,
    "level": "normal",
    "content": "redacted"
  },
  "terminal_status": "handed_off",
  "phase_summaries": [
    {
      "outcome": "handoff",
      "phase_execution_id": "phase-exec-1",
      "phase_id": "inspect-issue",
      "status": "completed"
    }
  ],
  "event_count": 25,
  "event_types": [
    "run_started",
    "consumer_context_loaded",
    "phase_enter_requested",
    "effective_phase_computed",
    "tool_candidates_computed",
    "knowledge_surface_unavailable",
    "memory_surface_ready",
    "memory_surface_ready",
    "memory_operation_eligible",
    "memory_operation_eligible",
    "memory_operation_eligible",
    "skill_activated",
    "phase_started",
    "memory_trigger_evaluated",
    "model_request_started",
    "model_request_completed",
    "tool_invoked",
    "tool_completed",
    "model_request_started",
    "model_request_completed",
    "outcome_selected",
    "phase_result_ready",
    "transition_selected",
    "run_completed",
    "session_usage_updated"
  ],
  "usage": {
    "accepted_semantic_actions": 2,
    "cost": {
      "amount": null,
      "currency": null
    },
    "duration_ms": 8241,
    "embedding_requests": 0,
    "knowledge_requests": 0,
    "memory_requests": 0,
    "model_calls": 2,
    "tokens": {
      "input_tokens": 6913,
      "output_tokens": 163,
      "total_tokens": 7076
    },
    "tool_calls": 1,
    "tool_retries": 0
  },
  "observations": [
    "The word-budget prompt names no Tool; one summarization Tool call completed and the Run handed off.",
    "Earlier short-prompt attempts completed without a Tool call; private verification retains those observations. Tool use is not guaranteed.",
    "Harness token totals exclude model requests made inside the Tool. The report records no monetary cost.",
    "No GitHub action, repository write, Knowledge retrieval or Memory request occurred.",
    "The original 2026-12-15 4o-mini capture is preserved byte-for-byte in a separate historical fixture directory."
  ],
  "sanitization": {
    "policy": "All events and sequence gaps retained. Only local absolute paths replaced by <runtime-state>, <workspace> or <home>; Harness applied field-based redaction. No event removed or fabricated.",
    "raw_report_sha256": "f31f3f8f2e57d5178675f4f33135b83603cd336978e8811b8b3b0ca7248e8d85",
    "raw_trace_sha256": "b764794ee098deea2e350411b8b7facc120a8f6091c97f0623e7b690ec355a6f"
  },
  "files": {
    "executed-recipe.json": "066dc1fc533bb36ef396dc7d332ec53bac5f1e2e09e4a6cc3c81023c4ca7766c",
    "maintainer-context.md": "ae522c45cc4b5ddc790379007936eefcdc20f9a005f01340bc88142b91268d20",
    "report.json": "c1d7fa381226c8e445fd8de9df5c482be1f16f5bc2bb4e03b36992ff37edbf6a",
    "agentpm.harness.json": "29191f0e3d72ae93f9cddfa533e94857a0d3d0b80a535a30665b6f40d4266fd5",
    "events.jsonl": "9a9697b44f1a57bace2c9cbea4e98a384ce8a52f7efb14e6b097c06ef5037728",
    "starter-prompt.txt": "62cd181dcd463b3b5068a22ed8d0694a5f7014ddd5942d7f8ca7f9052545caec"
  }
}
```

You can [read the recorded report](#recorded-report) or [inspect the full event trace](#full-event-trace) independently. Each file can be downloaded or read as complete structured text; no screenshot or browser script is needed to interpret it.

## 7. What to explore next

If you want to change what the agent does, [Build an Agent Package](/docs/v0.2/start/build-an-agent-package) creates a definition you own. If you want to learn the broader runtime model, see [Run with Harness](/docs/v0.2/run/harness). If you want to inspect a Tool independently, start with [Tools](/docs/v0.2/components/tools).

A successful first Run demonstrates one supported execution path. It does not, by itself, verify every Component, environment or future task.
