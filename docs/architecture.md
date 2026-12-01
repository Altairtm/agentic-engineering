# Architecture

## The trust pyramid

Where to invest time in the agents' environment, most important first:

1. **The codebase itself.** Code is the largest input an agent receives. Any hack,
   anti-pattern or dead code will be copied by the next agent as "the established pattern".
   Keep the garden weeded.
2. **Deterministic guardrails.** Lint rules, type systems, compilers, dependency rules and
   tests. Agents cannot argue with them, and they are reproducible.
3. **Verification.** Runtime checks (run the app, collect screenshots/videos/reports),
   property-based tests and, where it pays off, formal methods. Review shifts from reading
   diffs to inspecting **evidence**.
4. **Prose.** `AGENTS.md`, rules and skills. Needed for judgment calls, but unenforceable,
   so it is the last resort.

## Components

```
host repo
├── agents.config.yml          # the only file the host edits
├── AGENTS.md                  # prose layer (kept short)
└── .github/workflows/         # thin wrappers that call the reusable workflows

agentic (this repo)
├── src/agentic/
│   ├── config.py              # schema + loader for agents.config.yml
│   ├── cli.py                 # `agentic` command
│   ├── llm/                   # provider-agnostic LLM client (planned)
│   ├── github/                # issues, PRs, labels, comments (planned)
│   ├── gates/                 # runs gates, collects evidence (planned)
│   └── agents/                # planner, builder, reviewer, gardener (planned)
├── prompts/                   # one prompt per role, versioned
└── .github/workflows/         # reusable workflows (planned)
```

## Agent loop

```
idea ──► Planner ──► issues ──► Builder ──► PR ──► gates ──► Reviewer ──► merge
                                   ▲                  │           │
                                   └──── fix ◄────────┘           │
                                                                  ▼
                                              recurring finding ──► Gardener
                                                                  │
                                              new lint rule / test ◄┘
```

The **correction → rule** loop is the heart of the system: every recurring review finding
should end up as a deterministic check, so there is less to review over time.

## Safety defaults

- Auto-merge is **off** by default and, when on, requires a label plus all required gates.
- The builder has a daily issue quota (`max_issues_per_day`).
- Agents never edit `agents.config.yml` or workflow files without human approval.
