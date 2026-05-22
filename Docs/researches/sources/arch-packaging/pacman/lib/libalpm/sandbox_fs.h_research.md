# sandbox_fs.h Research

## Purpose
Declares internal filesystem sandbox API.

## Important Symbols / Config
- `_alpm_sandbox_fs_restrict_writes_to(alpm_handle_t *handle, const char *path)` returns `bool`.

## Dependencies
- Includes `alpm.h` for handle/type definitions.

## Integration Role
Consumed by `sandbox.c` as one stage of child hardening.

## Risks
- Single-function contract; caller must handle platform-dependent no-op semantics from implementation.

## Study Notes
This header intentionally keeps policy surface minimal: “restrict writes to path” rather than exposing ruleset details.
