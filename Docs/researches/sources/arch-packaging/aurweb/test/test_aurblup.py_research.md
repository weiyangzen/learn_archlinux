# Research: sources/arch-packaging/aurweb/test/test_aurblup.py

## Purpose
Validates `aurweb.scripts.aurblup` synchronization behavior for official provider data import, cleanup, and repository change handling.

## Important Symbols / Config
- Fixtures create temporary ALPM DB environment via `aurweb.testing.alpm.AlpmDatabase`.
- Patches config options (`aurblup` db/server paths) for isolated runs.
- Core tests:
  - base import populates `OfficialProvider`
  - cleanup removes stale providers
  - repo change updates provider origin

## Dependencies
- `tempfile`, `py.path`, pytest, `unittest.mock`.
- Modules: `aurweb.scripts.aurblup`, `aurweb.models.OfficialProvider`.

## Integration Role
Protects package conflict and provider metadata pipeline fed from sync databases.

## Risks
- Depends on simulated ALPM database fixtures; may miss parser differences from real sync DB edge cases.

## Study Notes
- Focused script-level test; useful reference for data refresh semantics.
