# Research: sources/base-system/bash/lib/intl/os2compat.c

## Purpose
OS/2-specific compatibility layer for environment access and runtime path initialization used by libintl.

## Important Symbols / Config
- `_nl_getenv(const char *name)`: environment lookup via `DosScanEnv` (DLL-safe).
- Globals: `_nlos2_libdir`, `_nlos2_localealiaspath`, `_nlos2_localedir`, `libintl_nl_default_dirname`.
- Constructor `nlos2_initialize()` computes runtime paths from `GNULOCALEDIR`/`UNIXROOT` fallbacking to compile-time macros.

## Dependencies
- OS/2 API (`DosScanEnv`), `MAXPATHLEN`, compile-time `LIBDIR`, `LOCALE_ALIAS_PATH`, `LOCALEDIR`.

## Integration Role
Bootstraps OS/2 deployments where static install paths must be adapted at runtime.

## Risks
- Constructor allocates memory and does not free it (acceptable for process-lifetime config, but persistent leak by design).
- If derived path exceeds `MAXPATHLEN`, `libintl_nl_default_dirname` remains unchanged.

## Study Notes
- `#define OS2_AWARE` prevents recursive macro remapping while compiling this unit.
