# Fusion Documentation

Superproject-level documentation. Component documentation lives in
`../transformers/docs/` (engine) and `../code/docs/` (launcher workspace).

| Document | Purpose |
|---|---|
| `AGENTS_RULES_INDEX.md` | Numbered rule registry for the whole superproject |
| `SUPERPROJECT_OVERVIEW.md` | Repository map: submodules, pins, canonical links |
| `PROGRESS.md` | Short progress log (append-only, newest entries on top) |

## Canonical links

- Engine: https://github.com/origin-corps/transformers
- Launcher: https://github.com/origin-corps/code
- Superproject: https://github.com/origin-corps/fusion
- UI: https://github.com/origin-corps-team/transformers-ui
- Website: https://origin-corps.vercel.app

Legacy `origin-labs-ai` URLs redirect to the `origin-corps` organization.
New documentation must use the canonical URLs above.

## Progress log discipline

`PROGRESS.md` is the single short progress record for the superproject.
Append one dated entry per landing (what changed, commit hash, tests run).
Keep entries short — detail belongs in component docs, this file is the index.
