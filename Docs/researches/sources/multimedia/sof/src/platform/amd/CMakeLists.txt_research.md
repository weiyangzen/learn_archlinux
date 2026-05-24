# Research: sources/multimedia/sof/src/platform/amd/CMakeLists.txt

Source group: `group-025924-f0f1f0540f9f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/sof/src/platform/amd/CMakeLists.txt`

### Purpose
Top-level AMD platform build selector for SOF: it always includes shared AMD code and then conditionally includes exactly one platform-specific subdirectory based on config flags.

### Important symbols / configuration
- `add_subdirectory(common)`: unconditional inclusion of common AMD platform sources.
- Mutually exclusive conditional chain:
  - `CONFIG_RENOIR` → `add_subdirectory(renoir)`
  - `CONFIG_REMBRANDT` → `add_subdirectory(rembrandt)`
  - `CONFIG_VANGOGH` → `add_subdirectory(vangogh)`
  - `CONFIG_ACP_6_3` → `add_subdirectory(acp_6_3)`
  - `CONFIG_ACP_7_0` → `add_subdirectory(acp_7_0)`
- Uses `if/elseif`, so only the first true condition is selected.

### Dependencies
- Relies on CMake variables like `CONFIG_RENOIR` etc. being defined by the higher-level build configuration.
- Requires corresponding directories (`common`, `renoir`, `rembrandt`, `vangogh`, `acp_6_3`, `acp_7_0`) to exist and contain valid CMake logic.

### Integration role
Acts as the AMD platform dispatch point in the build graph:
- Pulls in shared AMD sources (`common`).
- Routes build to one specific AMD SoC/ACP implementation.
- Prevents multiple AMD target directories from being added in one pass via `elseif`.

### Risks
- If no `CONFIG_*` flag is set, only `common` is built; platform-specific components are omitted silently.
- If multiple config flags are true, precedence is implicit by order; later matches are ignored.
- Adding a new AMD platform requires editing this file; omission would make that platform unreachable from this entrypoint.

### Study notes
- Verify where `CONFIG_*` variables are generated/mapped (likely Kconfig/CMake bridge) to confirm intended exclusivity.
- Check whether a guard or diagnostic exists elsewhere for “no AMD platform selected” or conflicting selections.
- For platform bring-up, compare one platform subdir CMake file to understand what `common` provides vs. what is platform-owned.

