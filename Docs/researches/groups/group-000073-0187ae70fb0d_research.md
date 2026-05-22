# Group Research: `group-000073-0187ae70fb0d`

## Scope summary
This group covers four script-layer files under `archinstall/scripts`:
- package marker (`__init__.py`)
- full guided installer (`guided.py`)
- opinionated minimal installer (`minimal.py`)
- disk-only preparatory flow (`only_hd.py`)

Together they represent three operational tiers: complete provisioning, constrained provisioning, and storage-only setup. All rely on shared `archinstall.lib` orchestration and TUI-driven config confirmation before destructive disk actions.

## Cross-file integration notes
- Common control pattern: parse args/config -> optional TUI confirmation -> delayed warning -> filesystem operations -> installer-context actions.
- `guided.py` is the comprehensive path with mirrors/auth/apps/profile/services/snapshots/custom commands.
- `minimal.py` and `only_hd.py` are specialized entrypoints that intentionally skip broad configurability.
- Recursive `main(...)` retry behavior on cancellation appears in multiple scripts and may affect UX if repeatedly declined.

## Risks across group
- All non-dry-run flows can mutate disks; misuse risk is high.
- Demo/default credentials in `minimal.py` are unsafe for production contexts.
- Partial/specialized flows (`only_hd.py`) can be mistaken for full installation completion.

## Per-file research docs written
- `Docs/researches/sources/arch-packaging/archinstall/archinstall/scripts/__init__.py_research.md`
- `Docs/researches/sources/arch-packaging/archinstall/archinstall/scripts/guided.py_research.md`
- `Docs/researches/sources/arch-packaging/archinstall/archinstall/scripts/minimal.py_research.md`
- `Docs/researches/sources/arch-packaging/archinstall/archinstall/scripts/only_hd.py_research.md`
