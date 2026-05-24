# Research: sources/desktop/qtbase/tests/auto/sql/models/CMakeLists.txt

Source group: `group-016475-cf1af22c1683`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/sql/models/CMakeLists.txt`

### Purpose
Top-level CMake test aggregator for SQL model auto-tests in `qtbase`. It wires child test directories into the build, with optional GUI-related tests gated by Widgets availability.

### Important symbols / configuration
- `add_subdirectory(qsqlrelationaltablemodel)`
- `add_subdirectory(qsqltablemodel)`
- `if(TARGET Qt::Widgets)` conditional:
  - `add_subdirectory(qsqlquerymodel)`
  - `add_subdirectory(qsqlrelationaldelegate)`

Key behavior: two model tests are always included; two additional tests are only included when `Qt::Widgets` target exists.

### Dependencies
- Build-system dependency on CMake target discovery (`TARGET Qt::Widgets`).
- Implicit module dependency split:
  - Core SQL model tests (`qsqlrelationaltablemodel`, `qsqltablemodel`) do not require Widgets at this level.
  - Query/delegate tests are treated as Widgets-dependent.

### Integration role
Acts as the composition point for the `tests/auto/sql/models` subtree. It prevents attempting to build GUI-linked tests in non-Widgets configurations while still enabling non-GUI SQL model coverage.

### Risks / caveats
- Coverage variance by build configuration: Widgets-disabled builds silently skip `qsqlquerymodel` and `qsqlrelationaldelegate`.
- If a subtest’s real dependency differs from this gating (e.g., hidden Widgets use in “always-on” dirs), failures may surface downstream.

### Study notes
- To understand exact test scope, inspect each child directory’s own `CMakeLists.txt` and test sources.
- `TARGET Qt::Widgets` gating is an important pattern in Qt test infra for cross-config portability (headless/minimal vs full GUI builds).

