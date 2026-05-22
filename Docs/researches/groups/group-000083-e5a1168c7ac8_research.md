# Group Research: group-000083-e5a1168c7ac8

## Scope Summary
Group `group-000083-e5a1168c7ac8` covers two Archinstall documentation sources under `docs/installing/`:
- Guided installer operation and automation via config/creds JSON.
- Python/library installation paths across pacman, PyPI, and source builds.

Together they define the user onboarding surface for running Archinstall and acquiring its Python package in different environments.

## Cross-File Observations
- `guided.rst` is workflow-heavy and schema-adjacent, relying on external option tables for exactness.
- `python.rst` is channel-heavy, documenting artifact acquisition rather than install flow semantics.
- Both files emphasize environment context (official Arch ISO vs non-ISO/dev machine) to prevent unnecessary or incorrect setup.

## Per-File Research Docs Written
- `Docs/researches/sources/arch-packaging/archinstall/docs/installing/guided.rst_research.md`
- `Docs/researches/sources/arch-packaging/archinstall/docs/installing/python.rst_research.md`
