# Agentic Engineering

> Un sistema multiagente de IA reutilizable que puedes conectar a cualquier proyecto, construido sobre **confianza verificable**, no sobre esperanza.

🇬🇧 English documentation: [`docs/`](docs/README.md)

## La idea

Con agentes de IA cualquiera puede escribir muchísimo código. El reto ya no es *producir* código, sino **poder confiar** en lo que los agentes entregan sin revisar cada línea a mano.

Este proyecto toma esa idea y la convierte en un sistema que puedes instalar en tu repositorio. La confianza se construye invirtiendo en el *entorno* de los agentes, en este orden (una pirámide invertida):

| Capa | Qué es | Ejemplos |
|---|---|---|
| 1. Código | El código es la entrada más grande del agente: lo que hay, lo copia. | Buena arquitectura, APIs difíciles de usar mal, cero deuda técnica |
| 2. Reglas deterministas | Lo que el agente **no puede** saltarse. | Lint, tipos, compilador, pruebas |
| 3. Verificación | Evidencia de que funciona, no promesas. | Pruebas E2E, capturas, videos, verificación formal |
| 4. Prosa | El último recurso. | `AGENTS.md`, reglas, skills |

**Regla de oro:** cuando corriges a un agente, no agregas otra línea al prompt. Conviertes la corrección en una **comprobación determinista** (lint/prueba) o arreglas la causa raíz en el código.

## Los agentes

| Agente | Qué hace |
|---|---|
| 🧭 **Planner** | Convierte una idea en épicas e issues pequeños y verificables |
| 🔨 **Builder** | Toma issues, escribe el código y abre PRs |
| 🔍 **Reviewer** | Revisa **evidencia** (gates en verde, capturas, reportes), no solo el diff |
| 🌱 **Gardener** | Cuida el "jardín": detecta errores repetidos y propone reglas de lint o pruebas para eliminarlos |

## Cómo se adapta a tu proyecto

Todo vive en un solo archivo, `agents.config.yml`, en la raíz de tu repo:

```yaml
project: { name: my-app, language: typescript }
gates:
  - { name: lint,  run: "npm run lint" }
  - { name: types, run: "npx tsc --noEmit" }
  - { name: tests, run: "npm test" }
```

Ve el ejemplo completo en [`agents.config.example.yml`](agents.config.example.yml).

## Estado

🚧 **En construcción.** El avance se sigue en el Project **Agentic Engineering** y en [`docs/roadmap.md`](docs/roadmap.md).

```bash
pip install -e ".[dev]"
agentic validate -c agents.config.example.yml
```

## Contribuir

Lee [`CONTRIBUTING.md`](CONTRIBUTING.md). Este repo se construye con sus propias reglas: cada PR debe pasar lint, tipos y pruebas.

## Licencia

[MIT](LICENSE) © 2026 Juan Manuel ([@Altairtm](https://github.com/Altairtm))
