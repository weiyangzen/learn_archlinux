# Research: sources/base-system/bash/examples/loadables/finfo.c

## Purpose
`finfo` builtin prints file stat metadata in summary or single-attribute modes.

## Important Symbols/Config
- Option mask constants (`OPT_*`) drive selected output fields/time formats.
- Supports `/dev/fd/N` paths by switching to `fstat`.
- `printsome` handles one selected attribute; `printst` prints full report.
- Contains optional `NOBUILTIN` standalone mode scaffolding for independent compilation/testing.

## Dependencies
- `stat/lstat/fstat/readlink`, passwd/group lookup, time conversion (`ctime`), Bash argv conversion helpers.

## Integration Role
Shell-native file metadata inspector suitable for scripting and debugging without external `stat`.

## Risks
- Some printed numeric casts are narrow (`int`) and may truncate on unusual platforms.
- Time/string outputs are locale-dependent and not machine-stable.

## Study Notes
Shows a dual-use source pattern (builtin + optional CLI fallback) uncommon in this directory.
