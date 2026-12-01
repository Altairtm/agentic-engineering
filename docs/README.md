# Agentic Engineering — Documentation

A reusable multi-agent system you can plug into any software project, built on **verifiable trust**.

- [Architecture](architecture.md) — the trust pyramid and how the agents fit together
- [Roadmap](roadmap.md) — epics and issues (generated from `backlog/backlog.yml`)
- [Configuration](../agents.config.example.yml) — the one file a host project edits

## Core idea

With agents, anyone can produce a huge amount of code. The engineering job becomes keeping
(or raising) quality while output grows massively. That requires **trust**: not blind trust,
but an environment where agents are *forced* to do the right thing and must *prove* it.

**Golden rule:** when you correct an agent, don't add another line of prose. Turn the
correction into a deterministic check (lint rule, type, test) or remove the root cause in code.
