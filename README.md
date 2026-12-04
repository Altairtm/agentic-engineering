# 🤖 Agentic Engineering

> Un sistema multiagente de IA reutilizable que puedes conectar a cualquier proyecto de software, construido sobre **confianza verificable**, no sobre esperanza.

🇬🇧 [Read in English](README.en.md)

![Status](https://img.shields.io/badge/status-en%20construcci%C3%B3n-orange)
![License](https://img.shields.io/badge/license-MIT-blue)
![Python](https://img.shields.io/badge/python-3.11%2B-3776AB)

---

## 📌 ¿Qué es esto?

Con agentes de IA, cualquiera puede producir muchísimo código. El problema ya no es *escribir* código, sino **poder confiar** en lo que los agentes entregan sin revisar cada línea a mano.

**Agentic Engineering** es un sistema de varios agentes que trabajan juntos dentro de un repositorio de GitHub: uno planea, otro construye, otro revisa y otro mantiene la calidad a largo plazo. Lo importante no son los agentes en sí, sino el **entorno** que los obliga a hacer las cosas bien y a demostrarlo.

## 💡 La idea central: la pirámide de confianza

La confianza en los agentes se construye invirtiendo en su entorno, en este orden:

| # | Capa | Qué significa | Ejemplos |
|---|---|---|---|
| 1 | **Código** | El código es lo que más lee un agente: si hay un mal patrón, lo copia. | Buena arquitectura, APIs difíciles de usar mal |
| 2 | **Reglas deterministas** | Comprobaciones que el agente **no puede** saltarse. | Lint, tipos, pruebas |
| 3 | **Verificación** | Evidencia de que funciona, no promesas. | Pruebas E2E, capturas, reportes |
| 4 | **Prosa** | Instrucciones escritas. Útiles, pero el último recurso. | `AGENTS.md`, reglas, skills |

> **Regla de oro:** cuando corriges a un agente, no agregas otra línea al prompt. Conviertes la corrección en una **comprobación automática** (regla de lint o prueba) para que ese error no vuelva a pasar.

## 🧩 Los agentes

| Agente | Rol | Qué hace |
|---|---|---|
| 🧭 **Planner** | Planeador | Convierte una idea en épicas e issues pequeños y verificables |
| 🔨 **Builder** | Constructor | Toma un issue, escribe el código y abre un Pull Request |
| 🔍 **Reviewer** | Revisor | Revisa **evidencia** (pruebas en verde, capturas), no solo el código |
| 🌱 **Gardener** | Jardinero | Detecta errores que se repiten y propone reglas para eliminarlos |

## 🔄 Cómo funciona

```mermaid
flowchart LR
    A[💡 Idea] --> B[🧭 Planner]
    B --> C[📋 Issues]
    C --> D[🔨 Builder]
    D --> E[🔀 Pull Request]
    E --> F{✅ Gates<br/>lint · tipos · pruebas}
    F -- falla --> D
    F -- pasa --> G[🔍 Reviewer]
    G -- cambios --> D
    G -- aprueba --> H[👤 Humano decide el merge]
    G -. error repetido .-> I[🌱 Gardener]
    I -. propuesta .-> J[👤 Humano aprueba]
    J -. error de código .-> F
    J -. error de criterio .-> K[🧪 Evals]
```

El humano siempre tiene la última palabra: los agentes **no fusionan nada** sin aprobación (a menos que tú lo actives explícitamente).

📐 Diagrama completo y detalles en [Arquitectura](docs/architecture.md).

## 🔌 Funciona con cualquier modelo de IA *(planeado)*

No está atado a ningún proveedor. Cada agente puede usar un modelo distinto:

| Tipo | Ejemplos |
|---|---|
| ☁️ Comerciales | Claude (Anthropic), OpenAI, OpenRouter, Groq |
| 💻 Locales y de código abierto | Ollama, LM Studio, vLLM |

Por ejemplo: un modelo potente para el **constructor**, que escribe código, y uno local y gratuito para el **revisor**. Cambiar de modelo solo requiere editar `agents.config.yml`, nunca el código.

## ⚙️ Cómo se adaptará a tu proyecto *(planeado)*

Todo se configura en un solo archivo, `agents.config.yml`, en la raíz de tu repo:

```yaml
project: { name: mi-app, language: typescript }

gates:                       # lo que todo PR debe pasar
  - { name: lint,  run: "npm run lint" }
  - { name: types, run: "npx tsc --noEmit" }
  - { name: tests, run: "npm test" }

agents:
  builder: { max_issues_per_day: 3 }
```

## 📚 Documentación

- [Arquitectura](docs/architecture.md): la pirámide de confianza, los agentes, el flujo completo y dónde vive cada cosa.
- [Configuración del repositorio](docs/repository-settings.md): cómo está protegida `main` y por qué.

🔒 **`main` está protegida:** nada entra sin pasar por un PR con `lint`, `types` y `tests` en verde, y cada PR debe estar al día con `main`.

## 🗺️ Roadmap

El avance se sigue en el tablero **[Agentic Engineering](https://github.com/users/Altairtm/projects/3)**.

| Versión | Qué incluye | Estado |
|---|---|---|
| **v0.1.0** | Fundación, núcleo en Python y los 4 agentes | 🚧 En curso |
| **v0.2.0** | Reglas deterministas, verificación y GitHub Actions | ⏳ Pendiente |
| **v1.0.0** | Evals de agentes, plantillas, `agentic init` y lanzamiento | ⏳ Pendiente |
| **v2.0.0** | Dashboard visual para quien no programa | ⏸️ En pausa |

## 🌱 Por qué existe este proyecto

Lo estoy construyendo **paso a paso y a mano**, issue por issue, para entender a fondo cómo funciona un sistema multiagente en lugar de solo usarlo. Cada decisión queda documentada en los issues y Pull Requests, así que el historial del repo también sirve como guía para quien quiera aprender lo mismo.

La idea está inspirada en una charla sobre ingeniería con agentes que plantea que el trabajo del ingeniero ya no es escribir más código, sino construir el entorno que permite confiar en el código que escriben los agentes.

## 🤝 Contribuir

¡Las contribuciones son bienvenidas! Revisa los issues abiertos en el [tablero del proyecto](https://github.com/users/Altairtm/projects/3), y si encuentras un error o tienes una idea, abre un issue.

## 📄 Licencia

[MIT](LICENSE) © 2026 Juan Manuel ([@Altairtm](https://github.com/Altairtm))

## 👤 Autor

**Juan Manuel** · [@Altairtm](https://github.com/Altairtm)
