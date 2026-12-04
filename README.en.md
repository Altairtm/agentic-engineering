# 🤖 Agentic Engineering

> A reusable multi-agent AI system you can plug into any software project, built on **verifiable trust**, not hope.

🇪🇸 [Leer en español](README.md)

![Status](https://img.shields.io/badge/status-work%20in%20progress-orange)
![License](https://img.shields.io/badge/license-MIT-blue)
![Python](https://img.shields.io/badge/python-3.11%2B-3776AB)

---

## 📌 What is this?

With AI agents, anyone can produce a huge amount of code. The hard part is no longer *writing* code, but being able to **trust** what agents deliver without reviewing every line by hand.

**Agentic Engineering** is a system of agents that work together inside a GitHub repository: one plans, one builds, one reviews, and one keeps quality high over time. The key is not the agents themselves, but the **environment** that forces them to do the right thing and prove it.

## 💡 Core idea: the trust pyramid

Trust in agents is built by investing in their environment, in this order:

| # | Layer | Meaning | Examples |
|---|---|---|---|
| 1 | **Code** | Code is what agents read most: if there's a bad pattern, they copy it. | Good architecture, hard-to-misuse APIs |
| 2 | **Deterministic rules** | Checks an agent **cannot** skip. | Lint, types, tests |
| 3 | **Verification** | Evidence that it works, not promises. | E2E tests, screenshots, reports |
| 4 | **Prose** | Written instructions. Useful, but the last resort. | `AGENTS.md`, rules, skills |

> **Golden rule:** when you correct an agent, don't add another line to the prompt. Turn the correction into an **automated check** (lint rule or test) so the mistake can't happen again.

## 🧩 The agents

| Agent | What it does |
|---|---|
| 🧭 **Planner** | Turns an idea into epics and small, verifiable issues |
| 🔨 **Builder** | Picks an issue, writes the code and opens a Pull Request |
| 🔍 **Reviewer** | Reviews **evidence** (green tests, screenshots), not just the code |
| 🌱 **Gardener** | Spots recurring mistakes and proposes rules to eliminate them |

## 🔄 How it works

```mermaid
flowchart LR
    A[💡 Idea] --> B[🧭 Planner]
    B --> C[📋 Issues]
    C --> D[🔨 Builder]
    D --> E[🔀 Pull Request]
    E --> F{✅ Gates<br/>lint · types · tests}
    F -- fails --> D
    F -- passes --> G[🔍 Reviewer]
    G -- changes --> D
    G -- approves --> H[👤 Human decides the merge]
    G -. recurring issue .-> I[🌱 Gardener]
    I -. proposal .-> J[👤 Human approves]
    J -. code mistake .-> F
    J -. judgment mistake .-> K[🧪 Evals]
```

A human always has the final say: agents **never merge** without approval (unless you explicitly turn it on).

📐 Full diagram and details in [Architecture](docs/architecture.md).

## 🔌 Works with any AI model *(planned)*

It's not tied to any provider. Each agent can use a different model:

| Type | Examples |
|---|---|
| ☁️ Commercial | Claude (Anthropic), OpenAI, OpenRouter, Groq |
| 💻 Local & open source | Ollama, LM Studio, vLLM |

For example: a strong model for the **builder**, which writes code, and a free local one for the **reviewer**. Switching models only requires editing `agents.config.yml`, never the code.

## ⚙️ How it will adapt to your project *(planned)*

Everything is configured in one file, `agents.config.yml`, at the root of your repo:

```yaml
project: { name: my-app, language: typescript }

gates:                       # what every PR must pass
  - { name: lint,  run: "npm run lint" }
  - { name: types, run: "npx tsc --noEmit" }
  - { name: tests, run: "npm test" }

agents:
  builder: { max_issues_per_day: 3 }
```

## 📚 Documentation

- [Architecture](docs/architecture.md): the trust pyramid, the agents, the full flow and where everything lives.
- [Repository settings](docs/repository-settings.md): how `main` is protected and why.

🔒 **`main` is protected:** nothing gets in without a PR with `lint`, `types` and `tests` green, and every PR must be up to date with `main`.

## 🗺️ Roadmap

Progress is tracked on the **[Agentic Engineering](https://github.com/users/Altairtm/projects/3)** board.

| Version | Scope | Status |
|---|---|---|
| **v0.1.0** | Foundations, Python core and the 4 agents | 🚧 In progress |
| **v0.2.0** | Deterministic rules, verification and GitHub Actions | ⏳ Planned |
| **v1.0.0** | Agent evals, templates, `agentic init` and release | ⏳ Planned |
| **v2.0.0** | Visual dashboard for non-programmers | ⏸️ On hold |

## 🌱 Why this project exists

I'm building it **step by step, by hand**, issue by issue, to deeply understand how a multi-agent system works instead of just using one. Every decision is documented in issues and Pull Requests, so the repo history doubles as a guide for anyone who wants to learn the same.

It is inspired by a talk on agentic engineering arguing that an engineer's job is no longer writing more code, but building the environment that makes agent-written code trustworthy.

## 🤝 Contributing

Contributions are welcome! Check the open issues on the [project board](https://github.com/users/Altairtm/projects/3), and open an issue if you find a bug or have an idea.

## 📄 License

[MIT](LICENSE) © 2026 Juan Manuel ([@Altairtm](https://github.com/Altairtm))

## 👤 Author

**Juan Manuel** · [@Altairtm](https://github.com/Altairtm)
