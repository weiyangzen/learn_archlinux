# Research: sources/base-system/acl/test/runwrapper

## Purpose
Wrapper script around `test/run` that conditionally preloads the test lookup shared library so passwd/group resolution uses fixture-backed overrides.

## Important Symbols / Config
- Checks `.libs/libtestlookup.so` in current working directory.
- If present, exports `LD_PRELOAD` with that path.
- Delegates execution to `${srcdir:-${PWD}}/test/run "$@"`.

## Dependencies
- Bash runtime.
- Built shared library from `libtestlookup.la` build target.

## Integration Role
Automake `TEST_LOG_COMPILER` entrypoint; ensures tests can run with deterministic identity/group lookups independent of host `/etc/passwd` and `/etc/group` content.

## Risks
- `LD_PRELOAD` is platform/linker dependent and may be blocked in hardened environments.
- Assumes Linux-style `.so` naming/path.

## Study Notes
- Falls back gracefully when library is absent by simply invoking `run` without preload.
