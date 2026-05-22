# Group Research: group-000003-cebeeabe6e5b

## Scope Summary
This group covers two repository utility scripts under `scripts/`:
- One Bash workflow for shallow clone/update of selected upstream projects, with explicit case-sensitivity guidance for macOS environments.
- One Python inventory tool that scans git submodules and reports text/code physical line counts using extension and content heuristics.

Together they support source acquisition and sizing analysis for study workflows in `learn_archlinux`.

## Cross-File Integration Notes
- `clone-case-sensitive-sources.sh` addresses external source checkout concerns outside the submodule tree.
- `source_inventory.py` targets in-repo submodules discovered from `.gitmodules` and emits tabular metrics.
- Combined risk profile includes destructive git reset behavior (shell script) and heuristic counting/classification inaccuracies (Python script).

## Per-File Research Docs Written
- `Docs/researches/scripts/clone-case-sensitive-sources.sh_research.md`
- `Docs/researches/scripts/source_inventory.py_research.md`
