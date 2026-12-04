# Architecture / Arquitectura

🇬🇧 How Agentic Engineering works: the idea behind it, the agents, how work flows from an idea to `main`, and where everything lives.
🇪🇸 Cómo funciona Agentic Engineering: la idea detrás, los agentes, cómo viaja el trabajo desde una idea hasta `main` y dónde vive cada cosa.

---

## 🇬🇧 English

### The trust pyramid

Trust in agents is built by investing in their environment, most important first:

| # | Layer | What it means |
|---|---|---|
| 1 | **Code** | Agents copy what they read. A clean codebase is the best instruction. |
| 2 | **Deterministic rules** | Lint, types, tests and branch protection. Agents cannot skip them. |
| 3 | **Verification** | Evidence that a change works: test output, screenshots, reports, evals. |
| 4 | **Prose** | Prompts, `AGENTS.md`, skills. Useful, but the last resort. |

**Golden rule:** when an agent makes a mistake, don't add another line to the prompt. Turn the correction into an automated check, or into an eval case if no check can catch it.

### The agents

| Agent | Job | Never does |
|---|---|---|
| 🧭 **Planner** | Turns an idea into small, verifiable issues. Writes a technical design first for large ideas. | Creates issues for a large idea before a human approves the design |
| 🔨 **Builder** | Implements one issue on its own branch and opens a PR. | Pushes to `main`, runs arbitrary commands, merges |
| 🔍 **Reviewer** | Checks the PR against the issue, using the diff and the evidence only. | Sees the builder's reasoning, merges |
| 🌱 **Gardener** | Finds repeated mistakes and proposes a rule or an eval case. | Changes rules or evals by itself |

There is no coordinator agent: coordination is plain code and GitHub events (labels, PR events, a daily schedule), which always behave the same way.

### The flow

```mermaid
flowchart TD
    idea["💡 Idea"]

    subgraph AG["🤖 Agents · E3"]
        planner["🧭 Planner<br/>+ design phase #14"]
        builder["🔨 Builder<br/>no arbitrary commands #15"]
        reviewer["🔍 Reviewer<br/>independent context #16"]
        gardener["🌱 Gardener #17"]
    end

    subgraph GH["🐙 GitHub"]
        issues["📋 Issues<br/>templates #4"]
        sched{{"🗓️ Deterministic scheduling #15<br/>closed dependencies · priority"}}
        pr["🔀 Pull Request<br/>template #4"]
        main[("🔒 main<br/>protect-main #5<br/>up to date with main")]
    end

    subgraph GATES["✅ Gates · CI #2"]
        lint["lint · ruff"]
        types["types · mypy"]
        tests["tests · pytest"]
        protected["protected paths #23"]
    end

    human1(["👤 Human: approves design"])
    human2(["👤 Human: decides the merge"])
    human3(["👤 Human: approves rules and cases"])

    proposal["📝 Rule proposal<br/>template #4"]
    rules["📏 New rule<br/>lint · types · test"]
    evals["🧪 Evals · E10"]
    core["⚙️ Python core · E2<br/>config · LLM client · GitHub client · CLI"]
    llm["🧠 AI models, one per agent #8<br/>Claude · OpenAI · local Ollama"]

    idea --> planner
    planner -->|large idea: design| human1
    human1 -->|approved| issues
    planner -->|small idea| issues
    issues --> sched
    sched -->|agent:build| builder
    builder -->|opens| pr
    pr --> GATES
    GATES -->|fail| builder
    GATES -->|pass| reviewer
    reviewer -->|requests changes| builder
    reviewer -->|approves| human2
    human2 -->|squash merge| main
    reviewer -.->|categorized findings| gardener
    gardener -.->|repeated mistake| proposal
    proposal -.-> human3
    human3 -.->|code mistake| rules
    human3 -.->|judgment mistake| evals
    rules -.-> GATES
    evals -.->|before changing a prompt or model| AG
    AG --- core
    core --- llm

    classDef built fill:#1f6f43,stroke:#2ea043,color:#fff
    classDef planned fill:#30363d,stroke:#8b949e,color:#c9d1d9,stroke-dasharray:4 3
    classDef person fill:#1f4e79,stroke:#58a6ff,color:#fff
    class lint,types,tests,main,issues,pr,proposal built
    class planner,builder,reviewer,gardener,sched,protected,rules,evals,core,llm planned
    class human1,human2,human3 person
```

🟩 Built · ⬛ Planned · 🟦 Human decision

**Why gates come before the reviewer:** gates are cheap, repeatable and objective; the reviewer uses a model, costs tokens and checks judgment ("does it do what the issue asked?"). Broken code goes back to the builder before anyone spends money reviewing it.

### Progressive autonomy

A human approves every merge at first. As rules accumulate and metrics prove the system reliable (revert rate, review findings, eval scores), more PRs can merge automatically (#32). Rules, eval cases and large designs always stay with a human.

### Safety defaults

- Auto-merge is **off** by default.
- The builder has a daily quota, a token budget and a time limit; the `agent:stop` label stops every agent (#33).
- Agents can't change config, workflows, lint/type settings or eval cases without human approval (#23).
- Issue and comment text is treated as untrusted input (#15).

### Where everything lives

No database is needed: GitHub is the system of record.

| What | Where |
|---|---|
| Agent code, prompts, config, rules, eval cases | Files in the repository (Git keeps the history) |
| Tasks, status, priority | Issues and labels |
| What each agent did and why | Pull requests and their comments |
| Progress | The GitHub Projects board |
| API keys | GitHub Secrets (encrypted) |
| Where agents run | GitHub Actions: a temporary machine per run |
| The model | The provider's servers, or your own machine with Ollama |

---

## 🇪🇸 Español

### La pirámide de confianza

La confianza en los agentes se construye invirtiendo en su entorno, de lo más importante a lo menos:

| # | Capa | Qué significa |
|---|---|---|
| 1 | **Código** | Los agentes copian lo que leen. Un código limpio es la mejor instrucción. |
| 2 | **Reglas deterministas** | Lint, tipos, pruebas y protección de rama. Los agentes no pueden saltárselas. |
| 3 | **Verificación** | Evidencia de que un cambio funciona: salida de pruebas, capturas, reportes, evals. |
| 4 | **Prosa** | Prompts, `AGENTS.md`, skills. Útil, pero el último recurso. |

**Regla de oro:** cuando un agente se equivoca, no agregues otra línea al prompt. Convierte la corrección en una comprobación automática, o en un caso de eval si ninguna comprobación puede detectarlo.

### Los agentes

| Agente | Trabajo | Nunca hace |
|---|---|---|
| 🧭 **Planeador** | Convierte una idea en issues pequeños y verificables. Para ideas grandes, primero escribe un diseño técnico. | Crear issues de una idea grande antes de que una persona apruebe el diseño |
| 🔨 **Constructor** | Implementa un issue en su propia rama y abre un PR. | Hacer push a `main`, ejecutar comandos arbitrarios, fusionar |
| 🔍 **Revisor** | Compara el PR con el issue, usando solo el diff y la evidencia. | Ver el razonamiento del constructor, fusionar |
| 🌱 **Jardinero** | Encuentra errores repetidos y propone una regla o un caso de eval. | Cambiar reglas o evals por su cuenta |

No hay agente coordinador: la coordinación es código simple y eventos de GitHub (etiquetas, eventos de PR, un horario diario), que siempre se comportan igual.

### El flujo

El diagrama de la sección en inglés aplica igual. En resumen: idea → planeador → issues → planificación determinista → constructor → PR → gates → revisor → una persona decide el merge. Los hallazgos del revisor alimentan al jardinero, que propone reglas o casos de eval que una persona aprueba.

**Por qué los gates van antes del revisor:** los gates son baratos, repetibles y objetivos; el revisor usa un modelo, cuesta tokens y revisa criterio ("¿hace lo que pedía el issue?"). El código roto regresa al constructor antes de gastar dinero en revisarlo.

### Autonomía progresiva

Al principio una persona aprueba cada merge. Conforme se acumulan reglas y las métricas demuestran que el sistema es confiable (PRs revertidos, hallazgos de revisión, calificación de los evals), más PRs pueden fusionarse solos (#32). Las reglas, los casos de eval y los diseños grandes siempre quedan en manos de una persona.

### Valores seguros por defecto

- El auto-merge viene **apagado** por defecto.
- El constructor tiene cuota diaria, presupuesto de tokens y tiempo máximo; la etiqueta `agent:stop` detiene a todos los agentes (#33).
- Los agentes no pueden cambiar la configuración, los workflows, los ajustes de lint y tipos ni los casos de eval sin aprobación humana (#23).
- El texto de issues y comentarios se trata como entrada no confiable (#15).

### Dónde vive cada cosa

No se necesita base de datos: GitHub es el registro del sistema.

| Qué | Dónde |
|---|---|
| Código de los agentes, prompts, configuración, reglas, casos de eval | Archivos del repositorio (Git guarda el historial) |
| Tareas, estado, prioridad | Issues y etiquetas |
| Qué hizo cada agente y por qué | Pull requests y sus comentarios |
| Avance | El tablero de GitHub Projects |
| API keys | GitHub Secrets (cifrados) |
| Dónde corren los agentes | GitHub Actions: una máquina temporal por ejecución |
| El modelo | Los servidores del proveedor, o tu propia compu con Ollama |
