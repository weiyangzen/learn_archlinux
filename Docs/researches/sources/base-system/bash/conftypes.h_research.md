# Research: sources/base-system/bash/conftypes.h

## Purpose
Small portability header defining canonical runtime strings for `HOSTTYPE`, `OSTYPE`, and `MACHTYPE` from configure-provided constants.

## Important Symbols / Config
- Include guard: `_CONFTYPES_H_`.
- Default mappings:
  - `HOSTTYPE -> CONF_HOSTTYPE`
  - `OSTYPE -> CONF_OSTYPE`
  - `MACHTYPE -> CONF_MACHTYPE`
- Special-case branch for `RHAPSODY`/`MACOSX` computes `HOSTTYPE` from CPU macros and constructs `MACHTYPE` as `HOSTTYPE-VENDOR-OSTYPE`.
- Fallbacks force unknown strings if macros are missing.

## Dependencies
- Relies on `CONF_HOSTTYPE`, `CONF_OSTYPE`, `CONF_MACHTYPE`, `CONF_VENDOR` produced by configure/build headers.
- Consumed by runtime code that exposes shell identity variables.

## Integration Role
Acts as a stable cross-file normalization layer so multiple translation units use identical host/os/machine strings.

## Risks
- Legacy Apple/Rhapsody branch may not reflect modern architecture naming expectations.
- If configure fails to populate `CONF_*`, runtime identity degrades to `"unknown"` silently.

## Study Notes
- Validate with generated headers when debugging unexpected `$HOSTTYPE/$OSTYPE/$MACHTYPE` values.
- Check preprocessor definitions for platform-specific build variants.
