# Research: sources/gaming/wine/dlls/apisetschema/apisetschema.spec

Source group: `group-018471-054244249192`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/apisetschema/Makefile.in`

- **Purpose**: Build definition for Wine’s `apisetschema.dll`, which packages API-set contract mapping data used at runtime.
- **Important symbols/config**:
  - `MODULE = apisetschema.dll`: output DLL name.
  - `EXTRADLLFLAGS = -Wb,--data-only`: marks this as a data-only DLL (no normal code exports expected).
  - `SOURCES = apisetschema.spec`: single source of truth is the `.spec` mapping file.
- **Dependencies**: Build depends only on Wine build tooling plus `apisetschema.spec`; runtime usefulness depends on many target DLLs referenced in the spec.
- **Integration role**: Connects Wine loader/import resolution to Windows API-set indirection by shipping contract-to-host mappings in a loadable module.
- **Risks**:
  - Data-only output means correctness is entirely in the spec data; bad mapping is a runtime resolution issue, not a compile-time failure.
  - Minimal build logic here can hide semantic breakage if spec format changes upstream.
- **Study notes**:
  - Verify where `--data-only` is consumed in Wine’s build/link pipeline.
  - Cross-check loader code that parses/uses `apiset` entries to understand failure behavior for missing/empty mappings.

## `sources/gaming/wine/dlls/apisetschema/apisetschema.spec`

- **Purpose**: Large declarative API-set table mapping contract names (e.g. `api-ms-win-*`, `ext-ms-win-*`) to concrete host DLLs (`kernelbase.dll`, `user32.dll`, etc.).
- **Important symbols/config**:
  - Repeated record form: `apiset <contract-name> = <host-dll>`.
  - Versioned contracts (`l1-1-0`, `l2-1-0`, etc.) encode API surface evolution.
  - Empty right-hand side appears in many entries (e.g. `... =`), signaling no concrete target declared in this table.
- **Dependencies**:
  - Strong runtime dependency on core hosts: `kernelbase.dll`, `kernel32.dll`, `advapi32.dll`, `user32.dll`, `combase.dll`, `gdi32.dll`, `shcore.dll`, `windows.storage.dll`, and others.
  - Indirect dependency on Wine implementations of those host DLL exports.
- **Integration role**:
  - Central compatibility layer for import redirection: binaries importing API-set contracts can be rebound to Wine’s concrete DLLs.
  - Especially important for modern Windows/UWP/OneCore-style contracts (`ext-ms-*`) that do not map 1:1 to legacy DLL import names.
- **Risks**:
  - **Coverage drift**: Windows adds/changes contracts; stale mappings cause load-time failures or wrong backend selection.
  - **Empty mappings**: contracts with no target may break applications that expect them to resolve.
  - **Semantic mismatch**: mapping to an existing DLL is not enough if that DLL lacks required behavior/version semantics.
  - **High blast radius**: this file influences many subsystems (security, shell, graphics, input, media, networking), so edits can regress unrelated apps/games.
- **Study notes**:
  - Prioritize validation of heavily used families: `api-ms-win-core-*`, `api-ms-win-security-*`, `ext-ms-win-ntuser-*`, `ext-ms-win-shell-*`.
  - Diff against recent Windows API-set schema snapshots to identify missing/new contracts.
  - Pair mapping review with host-DLL export coverage tests to catch “mapped but unimplemented” gaps.

