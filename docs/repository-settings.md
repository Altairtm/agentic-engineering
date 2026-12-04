# Repository settings / Configuración del repositorio

## 🔒 Branch protection / Protección de rama (`main`)

Ruleset: `protect-main`

| Rule / Regla | 🇬🇧 Why | 🇪🇸 Por qué |
|---|---|---|
| Require a pull request | Every change is reviewed in a PR | Todo cambio pasa por un PR |
| Require status checks: `lint`, `types`, `tests` | Broken code can't reach `main` | El código roto no puede llegar a `main` |
| Require branches to be up to date | Each PR is re-tested with the latest `main` before merging, so two PRs can't break `main` when combined | Cada PR se vuelve a probar con lo último de `main` antes del merge, así dos PRs no pueden romper `main` al juntarse |
| Block force pushes | History can't be rewritten | La historia no se puede reescribir |
| Restrict deletions | `main` can't be deleted | `main` no se puede borrar |
| Empty bypass list | No one skips the rules, not even admins | Nadie se salta las reglas, ni los admins |

## 🔀 Pull requests

- Squash merging only: one commit per issue on `main` / Solo squash: un commit por issue en `main`
- Head branches are deleted automatically after merge / Las ramas se borran solas al fusionar