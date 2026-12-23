# Representative APDS 1.0.0 conformance cases

These are published fixture expectations, not new semantic test results. The pinned schema and semantics remain normative. Resolved and packaged cases require their declared graph/content context.

## valid-agent

Valid agent.

Evaluation level: standalone. Schema-valid expectation: True. Rules: APDS-GRAPH-001, APDS-ID-002.

Fixture root manifest:
```json
{
  "$schema": "https://raw.githubusercontent.com/agentpm-dev/cli/refs/tags/apds-v1.0.0/standards/agentpm/1.0.0/manifest.schema.json",
  "kind": "agent",
  "name": "example",
  "version": "0.1.0",
  "description": "Starter AgentPM project",
  "tools": [],
  "skills": [],
  "knowledge": [],
  "memory": [],
  "profiles": [],
  "examples": [
    {
      "title": "Example prompt",
      "prompt": "Describe the user request this agent should handle."
    }
  ],
  "standard": {
    "id": "agentpm",
    "version": "1.0.0"
  }
}
```

Expected evaluation (with the declared context):
```json
{
  "status": "conformant",
  "findings": [],
  "unevaluated": []
}
```

[Original fixture](https://github.com/agentpm-dev/cli/blob/e308bfefb880f2a3a96cc08f4f87d61d3c55a76a/standards/agentpm/1.0.0/conformance/fixtures/valid/agent.json)

## valid-tool

Valid tool.

Evaluation level: standalone. Schema-valid expectation: True. Rules: APDS-GRAPH-001, APDS-TOOL-002.

Fixture root manifest:
```json
{
  "$schema": "https://raw.githubusercontent.com/agentpm-dev/cli/refs/tags/apds-v1.0.0/standards/agentpm/1.0.0/manifest.schema.json",
  "kind": "tool",
  "name": "example",
  "version": "0.1.0",
  "description": "Starter AgentPM project",
  "runtime": {
    "type": "python",
    "version": "3",
    "dependencies": [
      "example-distribution>=1"
    ]
  },
  "files": [
    "main.py"
  ],
  "entrypoint": {
    "command": "python3",
    "args": [
      "main.py"
    ]
  },
  "inputs": {},
  "outputs": {},
  "standard": {
    "id": "agentpm",
    "version": "1.0.0"
  }
}
```

Expected evaluation (with the declared context):
```json
{
  "status": "conformant",
  "findings": [],
  "unevaluated": []
}
```

[Original fixture](https://github.com/agentpm-dev/cli/blob/e308bfefb880f2a3a96cc08f4f87d61d3c55a76a/standards/agentpm/1.0.0/conformance/fixtures/valid/tool.json)

## valid-skill

Valid skill.

Evaluation level: standalone. Schema-valid expectation: True. Rules: APDS-GRAPH-001, APDS-SKILL-001.

Fixture root manifest:
```json
{
  "$schema": "https://raw.githubusercontent.com/agentpm-dev/cli/refs/tags/apds-v1.0.0/standards/agentpm/1.0.0/manifest.schema.json",
  "kind": "skill",
  "name": "example",
  "version": "0.1.0",
  "description": "Starter AgentPM project",
  "skill": {
    "entrypoint": "SKILL.md"
  },
  "standard": {
    "id": "agentpm",
    "version": "1.0.0"
  }
}
```

Expected evaluation (with the declared context):
```json
{
  "status": "conformant",
  "findings": [],
  "unevaluated": []
}
```

[Original fixture](https://github.com/agentpm-dev/cli/blob/e308bfefb880f2a3a96cc08f4f87d61d3c55a76a/standards/agentpm/1.0.0/conformance/fixtures/valid/skill.json)

## valid-knowledge

Valid knowledge.

Evaluation level: standalone. Schema-valid expectation: True. Rules: APDS-GRAPH-001, APDS-KNOW-001.

Fixture root manifest:
```json
{
  "$schema": "https://raw.githubusercontent.com/agentpm-dev/cli/refs/tags/apds-v1.0.0/standards/agentpm/1.0.0/manifest.schema.json",
  "kind": "knowledge",
  "name": "example",
  "version": "0.1.0",
  "description": "Starter AgentPM project",
  "knowledge": {
    "mode": "context",
    "content_type": "documentation",
    "documents": [
      {
        "path": "knowledge/docs/context.md",
        "content_type": "text/markdown",
        "role": "context",
        "description": "Starter context document."
      }
    ],
    "retrieval": {
      "strategy": "full_context"
    }
  },
  "standard": {
    "id": "agentpm",
    "version": "1.0.0"
  }
}
```

Expected evaluation (with the declared context):
```json
{
  "status": "conformant",
  "findings": [],
  "unevaluated": []
}
```

[Original fixture](https://github.com/agentpm-dev/cli/blob/e308bfefb880f2a3a96cc08f4f87d61d3c55a76a/standards/agentpm/1.0.0/conformance/fixtures/valid/knowledge.json)

## valid-memory

Valid memory.

Evaluation level: standalone. Schema-valid expectation: True. Rules: APDS-GRAPH-001, APDS-MEM-001.

Fixture root manifest:
```json
{
  "$schema": "https://raw.githubusercontent.com/agentpm-dev/cli/refs/tags/apds-v1.0.0/standards/agentpm/1.0.0/manifest.schema.json",
  "kind": "memory",
  "name": "example",
  "version": "0.1.0",
  "description": "Starter AgentPM project",
  "readme": "README.md",
  "memory": {
    "scopes": {
      "user": {
        "description": "The user whose memory is being retained."
      }
    },
    "record_types": {
      "user_preference": {
        "version": "1.0.0",
        "description": "Durable structured preferences for one user.",
        "schema": "schemas/user-preference.schema.json"
      }
    },
    "spaces": {
      "profile": {
        "description": "The current durable profile for one user.",
        "model": "document",
        "record_types": [
          "user_preference"
        ],
        "scope": [
          "user"
        ],
        "retrieval": {
          "modes": [
            "key"
          ]
        }
      }
    }
  },
  "standard": {
    "id": "agentpm",
    "version": "1.0.0"
  }
}
```

Expected evaluation (with the declared context):
```json
{
  "status": "conformant",
  "findings": [],
  "unevaluated": []
}
```

[Original fixture](https://github.com/agentpm-dev/cli/blob/e308bfefb880f2a3a96cc08f4f87d61d3c55a76a/standards/agentpm/1.0.0/conformance/fixtures/valid/memory.json)

## valid-profile

Valid profile.

Evaluation level: standalone. Schema-valid expectation: True. Rules: APDS-GRAPH-001, APDS-PROFILE-001.

Fixture root manifest:
```json
{
  "$schema": "https://raw.githubusercontent.com/agentpm-dev/cli/refs/tags/apds-v1.0.0/standards/agentpm/1.0.0/manifest.schema.json",
  "kind": "profile",
  "name": "example",
  "version": "0.1.0",
  "description": "Starter AgentPM project",
  "readme": "README.md",
  "profile": {
    "identity": {
      "role": "Support assistant"
    },
    "objectives": [
      "Help the user reach a clear next step."
    ],
    "communication": {
      "tone": [
        "clear",
        "helpful"
      ],
      "verbosity": "concise"
    }
  },
  "standard": {
    "id": "agentpm",
    "version": "1.0.0"
  }
}
```

Expected evaluation (with the declared context):
```json
{
  "status": "conformant",
  "findings": [],
  "unevaluated": []
}
```

[Original fixture](https://github.com/agentpm-dev/cli/blob/e308bfefb880f2a3a96cc08f4f87d61d3c55a76a/standards/agentpm/1.0.0/conformance/fixtures/valid/profile.json)

## valid-loop

Valid loop.

Evaluation level: standalone. Schema-valid expectation: True. Rules: APDS-GRAPH-001, APDS-LOOP-001.

Fixture root manifest:
```json
{
  "$schema": "https://raw.githubusercontent.com/agentpm-dev/cli/refs/tags/apds-v1.0.0/standards/agentpm/1.0.0/manifest.schema.json",
  "kind": "loop",
  "name": "example",
  "version": "0.1.0",
  "description": "Starter AgentPM project",
  "readme": "README.md",
  "loop": {
    "archetype": "review_execute_escalate",
    "entry_phase": "assess",
    "limits": {
      "max_steps": 8
    },
    "phases": [
      {
        "id": "assess",
        "objective": "Assess the current task state and decide whether work can proceed safely.",
        "outcomes": [
          {
            "id": "proceed",
            "description": "The task can proceed to execution."
          },
          {
            "id": "handoff",
            "description": "The task should be handed off instead of executed here."
          }
        ]
      },
      {
        "id": "execute",
        "objective": "Perform the bounded unit of work and prepare the result for review."
      },
      {
        "id": "review",
        "objective": "Review the work and decide whether to finish or iterate once more.",
        "outcomes": [
          {
            "id": "needs-more-work",
            "description": "The work needs another execution pass before it can finish."
          },
          {
            "id": "ready",
            "description": "The work is ready to finish."
          }
        ]
      }
    ],
    "transitions": [
      {
        "from": "assess",
        "on": "proceed",
        "to": "execute"
      },
      {
        "from": "assess",
        "on": "handoff",
        "to": "$handoff"
      },
      {
        "from": "execute",
        "on": "complete",
        "to": "review"
      },
      {
        "from": "review",
        "on": "needs-more-work",
        "to": "execute"
      },
      {
        "from": "review",
        "on": "ready",
        "to": "$end"
      }
    ],
    "checkpoints": [
      {
        "id": "approve-execution",
        "type": "approval",
        "before_phase": "review",
        "on_reject": "$handoff"
      }
    ],
    "error_policy": {
      "tool_failure": {
        "action": "retry",
        "max_retries": 1,
        "on_exhausted": "fail_phase"
      },
      "phase_failure": {
        "action": "handoff"
      }
    }
  },
  "standard": {
    "id": "agentpm",
    "version": "1.0.0"
  }
}
```

Expected evaluation (with the declared context):
```json
{
  "status": "conformant",
  "findings": [],
  "unevaluated": []
}
```

[Original fixture](https://github.com/agentpm-dev/cli/blob/e308bfefb880f2a3a96cc08f4f87d61d3c55a76a/standards/agentpm/1.0.0/conformance/fixtures/valid/loop.json)

## valid-template

Valid template.

Evaluation level: standalone. Schema-valid expectation: True. Rules: APDS-GRAPH-001, APDS-TEMPLATE-001.

Fixture root manifest:
```json
{
  "$schema": "https://raw.githubusercontent.com/agentpm-dev/cli/refs/tags/apds-v1.0.0/standards/agentpm/1.0.0/manifest.schema.json",
  "kind": "template",
  "name": "example",
  "version": "0.1.0",
  "description": "Starter AgentPM project",
  "template": {
    "display_name": "Example",
    "use_case": "starter",
    "execution_surfaces": [
      "agentpm-harness"
    ],
    "files_root": "template",
    "variables": [
      {
        "name": "project_name",
        "description": "Generated project name. Generation-time only; do not use for API keys, tokens, passwords, or runtime secrets.",
        "required": true,
        "default": "example"
      }
    ],
    "dependencies": {
      "tools": [],
      "agents": []
    },
    "entrypoints": [
      {
        "label": "Review generated scaffold",
        "command": "cat README.md"
      }
    ]
  },
  "standard": {
    "id": "agentpm",
    "version": "1.0.0"
  }
}
```

Expected evaluation (with the declared context):
```json
{
  "status": "conformant",
  "findings": [],
  "unevaluated": []
}
```

[Original fixture](https://github.com/agentpm-dev/cli/blob/e308bfefb880f2a3a96cc08f4f87d61d3c55a76a/standards/agentpm/1.0.0/conformance/fixtures/valid/template.json)

## invalid-agent-required

Invalid agent required.

Evaluation level: standalone. Schema-valid expectation: False. Rules: APDS-ID-002.

Fixture root manifest:
```json
{
  "$schema": "https://raw.githubusercontent.com/agentpm-dev/cli/refs/tags/apds-v1.0.0/standards/agentpm/1.0.0/manifest.schema.json",
  "kind": "agent",
  "name": "example",
  "version": "0.1.0",
  "tools": [],
  "skills": [],
  "knowledge": [],
  "memory": [],
  "profiles": [],
  "examples": [
    {
      "title": "Example prompt",
      "prompt": "Describe the user request this agent should handle."
    }
  ],
  "standard": {
    "id": "agentpm",
    "version": "1.0.0"
  }
}
```

Expected evaluation (with the declared context):
```json
{
  "status": "nonconformant",
  "findings": [
    {
      "rule_id": "APDS-ID-002",
      "document": "fixtures/invalid/invalid-agent-required.json",
      "path": "/description",
      "severity": "error"
    }
  ],
  "unevaluated": []
}
```

[Original fixture](https://github.com/agentpm-dev/cli/blob/e308bfefb880f2a3a96cc08f4f87d61d3c55a76a/standards/agentpm/1.0.0/conformance/fixtures/invalid/invalid-agent-required.json)

## binding-undeclared

Binding undeclared.

Evaluation level: standalone. Schema-valid expectation: True. Rules: APDS-BIND-001.

Fixture root manifest:
```json
{
  "$schema": "https://raw.githubusercontent.com/agentpm-dev/cli/refs/tags/apds-v1.0.0/standards/agentpm/1.0.0/manifest.schema.json",
  "kind": "agent",
  "name": "composed",
  "version": "1.0.0",
  "description": "Starter AgentPM project",
  "tools": ["@example/echo@1.0.0", "@example/publish@1.0.0"],
  "skills": ["@example/review@1.0.0"],
  "knowledge": ["@example/guide@1.0.0"],
  "memory": ["@example/notes@1.0.0"],
  "profiles": ["@example/global@1.0.0", "@example/phase@1.0.0"],
  "examples": [
    {
      "title": "Example prompt",
      "prompt": "Describe the user request this agent should handle."
    }
  ],
  "standard": {
    "id": "agentpm",
    "version": "1.0.0"
  },
  "loop": "@example/workflow@1.0.0",
  "bindings": {
    "global": {
      "skills": ["@example/review"],
      "tools": ["@example/echo", "@example/absent"],
      "profiles": ["@example/global"],
      "knowledge": ["@example/guide"],
      "memory": [
        {
          "package": "@example/notes",
          "spaces": ["summary"]
        }
      ]
    },
    "phases": {
      "draft": {
        "tools": ["@example/publish"]
      },
      "review": {
        "profiles": ["@example/phase"],
        "memory": [
          {
            "package": "@example/notes",
            "spaces": ["notes"],
            "operations": ["transform", "summarize"]
          }
        ]
      }
    },
    "mcp": [
      {
        "id": "workspace",
        "tools": ["@example/echo"]
      }
    ],
    "consumer_context": {
      "file": "context/user.json"
    }
  }
}
```

Expected evaluation (with the declared context):
```json
{
  "status": "nonconformant",
  "findings": [
    {
      "rule_id": "APDS-BIND-001",
      "document": "fixtures/invalid/binding-undeclared.json",
      "path": "/bindings/global/tools/1",
      "severity": "error"
    }
  ],
  "unevaluated": []
}
```

[Original fixture](https://github.com/agentpm-dev/cli/blob/e308bfefb880f2a3a96cc08f4f87d61d3c55a76a/standards/agentpm/1.0.0/conformance/fixtures/invalid/binding-undeclared.json)

Declared graph context (manifest paths are relative to the pinned conformance directory):
```json
{
  "complete": true,
  "artifacts": [
    {
      "id": "tool:echo@1.0.0",
      "identity": "@example/echo",
      "kind": "tool",
      "version": "1.0.0",
      "manifest": "fixtures/resolved/artifacts/tool-echo-1.0.0.json"
    },
    {
      "id": "tool:echo@2.0.0",
      "identity": "@example/echo",
      "kind": "tool",
      "version": "2.0.0",
      "manifest": "fixtures/resolved/artifacts/tool-echo-2.0.0.json"
    },
    {
      "id": "tool:publish@1.0.0",
      "identity": "@example/publish",
      "kind": "tool",
      "version": "1.0.0",
      "manifest": "fixtures/resolved/artifacts/tool-publish-1.0.0.json"
    },
    {
      "id": "skill:review@1.0.0",
      "identity": "@example/review",
      "kind": "skill",
      "version": "1.0.0",
      "manifest": "fixtures/resolved/artifacts/skill-review-1.0.0.json"
    },
    {
      "id": "skill:review@2.0.0",
      "identity": "@example/review",
      "kind": "skill",
      "version": "2.0.0",
      "manifest": "fixtures/resolved/artifacts/skill-review-2.0.0.json"
    },
    {
      "id": "profile:global@1.0.0",
      "identity": "@example/global",
      "kind": "profile",
      "version": "1.0.0",
      "manifest": "fixtures/resolved/artifacts/profile-global-1.0.0.json"
    },
    {
      "id": "profile:phase@1.0.0",
      "identity": "@example/phase",
      "kind": "profile",
      "version": "1.0.0",
      "manifest": "fixtures/resolved/artifacts/profile-phase-1.0.0.json"
    },
    {
      "id": "knowledge:guide@1.0.0",
      "identity": "@example/guide",
      "kind": "knowledge",
      "version": "1.0.0",
      "manifest": "fixtures/resolved/artifacts/knowledge-guide-1.0.0.json"
    },
    {
      "id": "loop:workflow@1.0.0",
      "identity": "@example/workflow",
      "kind": "loop",
      "version": "1.0.0",
      "manifest": "fixtures/resolved/artifacts/loop-workflow-1.0.0.json"
    },
    {
      "id": "memory:notes@1.0.0",
      "identity": "@example/notes",
      "kind": "memory",
      "version": "1.0.0",
      "manifest": "fixtures/resolved/artifacts/memory-notes-1.0.0.json"
    }
  ],
  "edges": [
    {
      "from": "root",
      "field": "/tools/0",
      "to": "tool:echo@1.0.0"
    },
    {
      "from": "root",
      "field": "/tools/1",
      "to": "tool:publish@1.0.0"
    },
    {
      "from": "root",
      "field": "/skills/0",
      "to": "skill:review@1.0.0"
    },
    {
      "from": "root",
      "field": "/profiles/0",
      "to": "profile:global@1.0.0"
    },
    {
      "from": "root",
      "field": "/profiles/1",
      "to": "profile:phase@1.0.0"
    },
    {
      "from": "root",
      "field": "/knowledge/0",
      "to": "knowledge:guide@1.0.0"
    },
    {
      "from": "root",
      "field": "/memory/0",
      "to": "memory:notes@1.0.0"
    },
    {
      "from": "root",
      "field": "/loop",
      "to": "loop:workflow@1.0.0"
    },
    {
      "from": "skill:review@1.0.0",
      "field": "/tools/0",
      "to": "tool:echo@1.0.0"
    },
    {
      "from": "skill:review@2.0.0",
      "field": "/tools/0",
      "to": "tool:echo@2.0.0"
    }
  ]
}
```

## phase-without-loop

Phase without loop.

Evaluation level: standalone. Schema-valid expectation: True. Rules: APDS-BIND-002.

Fixture root manifest:
```json
{
  "$schema": "https://raw.githubusercontent.com/agentpm-dev/cli/refs/tags/apds-v1.0.0/standards/agentpm/1.0.0/manifest.schema.json",
  "kind": "agent",
  "name": "composed",
  "version": "1.0.0",
  "description": "Starter AgentPM project",
  "tools": ["@example/echo@1.0.0", "@example/publish@1.0.0"],
  "skills": ["@example/review@1.0.0"],
  "knowledge": ["@example/guide@1.0.0"],
  "memory": ["@example/notes@1.0.0"],
  "profiles": ["@example/global@1.0.0", "@example/phase@1.0.0"],
  "examples": [
    {
      "title": "Example prompt",
      "prompt": "Describe the user request this agent should handle."
    }
  ],
  "standard": {
    "id": "agentpm",
    "version": "1.0.0"
  },
  "bindings": {
    "global": {
      "skills": ["@example/review"],
      "tools": ["@example/echo"],
      "profiles": ["@example/global"],
      "knowledge": ["@example/guide"],
      "memory": [
        {
          "package": "@example/notes",
          "spaces": ["summary"]
        }
      ]
    },
    "phases": {
      "draft": {
        "tools": ["@example/publish"]
      },
      "review": {
        "profiles": ["@example/phase"],
        "memory": [
          {
            "package": "@example/notes",
            "spaces": ["notes"],
            "operations": ["transform", "summarize"]
          }
        ]
      }
    },
    "mcp": [
      {
        "id": "workspace",
        "tools": ["@example/echo"]
      }
    ],
    "consumer_context": {
      "file": "context/user.json"
    }
  }
}
```

Expected evaluation (with the declared context):
```json
{
  "status": "nonconformant",
  "findings": [
    {
      "rule_id": "APDS-BIND-002",
      "document": "fixtures/invalid/phase-without-loop.json",
      "path": "/bindings/phases",
      "severity": "error"
    }
  ],
  "unevaluated": []
}
```

[Original fixture](https://github.com/agentpm-dev/cli/blob/e308bfefb880f2a3a96cc08f4f87d61d3c55a76a/standards/agentpm/1.0.0/conformance/fixtures/invalid/phase-without-loop.json)

## loop-target-unknown

Loop target unknown.

Evaluation level: standalone. Schema-valid expectation: True. Rules: APDS-LOOP-002.

Fixture root manifest:
```json
{
  "$schema": "https://raw.githubusercontent.com/agentpm-dev/cli/refs/tags/apds-v1.0.0/standards/agentpm/1.0.0/manifest.schema.json",
  "kind": "loop",
  "name": "workflow",
  "version": "1.0.0",
  "description": "Starter AgentPM project",
  "loop": {
    "entry_phase": "research",
    "phases": [
      {
        "id": "research",
        "objective": "Complete research.",
        "access": {
          "tools": true,
          "knowledge": true,
          "memory": {
            "read": true,
            "write": true
          }
        }
      },
      {
        "id": "draft",
        "objective": "Complete draft.",
        "access": {
          "tools": true,
          "knowledge": true,
          "memory": {
            "read": true,
            "write": true
          }
        }
      },
      {
        "id": "review",
        "objective": "Complete review.",
        "access": {
          "tools": false,
          "knowledge": true,
          "memory": {
            "read": false,
            "write": false
          }
        }
      },
      {
        "id": "publish",
        "objective": "Complete publish.",
        "access": {
          "tools": true,
          "knowledge": true,
          "memory": {
            "read": true,
            "write": true
          }
        }
      }
    ],
    "transitions": [
      {
        "from": "research",
        "on": "complete",
        "to": "missing"
      },
      {
        "from": "draft",
        "on": "complete",
        "to": "review"
      },
      {
        "from": "review",
        "on": "complete",
        "to": "publish"
      },
      {
        "from": "publish",
        "on": "complete",
        "to": "$end"
      }
    ],
    "limits": {
      "max_steps": 8
    },
    "checkpoints": [
      {
        "id": "approval",
        "type": "approval",
        "before_phase": "publish",
        "on_reject": "$handoff"
      }
    ],
    "error_policy": {
      "tool_failure": {
        "action": "retry",
        "max_retries": 1,
        "on_exhausted": "fail_phase"
      },
      "phase_failure": {
        "action": "handoff"
      }
    }
  },
  "standard": {
    "id": "agentpm",
    "version": "1.0.0"
  }
}
```

Expected evaluation (with the declared context):
```json
{
  "status": "nonconformant",
  "findings": [
    {
      "rule_id": "APDS-LOOP-002",
      "document": "fixtures/invalid/loop-target-unknown.json",
      "path": "/loop/transitions/0/to",
      "severity": "error"
    }
  ],
  "unevaluated": []
}
```

[Original fixture](https://github.com/agentpm-dev/cli/blob/e308bfefb880f2a3a96cc08f4f87d61d3c55a76a/standards/agentpm/1.0.0/conformance/fixtures/invalid/loop-target-unknown.json)
