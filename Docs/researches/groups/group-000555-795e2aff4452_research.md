# Group Research Trace: `group-000555-795e2aff4452`

## Scope Summary
This group covers pacman CLI utility interfaces and implementation for transaction management, terminal/UI output formatting, interactive prompts, and logging wrappers.

## Files Reviewed (Manifest Order)
1. `sources/arch-packaging/pacman/src/pacman/util.c`
2. `sources/arch-packaging/pacman/src/pacman/util.h`

## Per-File Research Docs Written
1. `Docs/researches/sources/arch-packaging/pacman/src/pacman/util.c_research.md`
2. `Docs/researches/sources/arch-packaging/pacman/src/pacman/util.h_research.md`

## Group-Level Notes
- `util.h` defines a broad shared API consumed across pacman command flows.
- `util.c` concentrates implementation details for output ergonomics (columns, wrapping, tables), package target summaries, and user input handling.
- A major architectural theme is high coupling via global `config` state and ALPM runtime handles.
