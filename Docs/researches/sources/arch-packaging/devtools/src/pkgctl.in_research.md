# Research: sources/arch-packaging/devtools/src/pkgctl.in

## Purpose
Unified command dispatcher for modern devtools workflows, replacing many legacy standalone scripts.

## Important Symbols / Config
- Sets `_DEVTOOLS_COMMAND='pkgctl'` for subcommand context and legacy warning suppression.
- Initializes workspace (`setup_workdir`) and config (`load_devtools_config`).
- Dispatch table for subcommands: `aur`, `auth`, `build`, `db`, `diff`, `issue`, `license`, `offload`, `release`, `repo`, `search`, `version`.
- For shell-module subcommands, sources specific library then calls `pkgctl_*` function.
- `--version` prints `pkgctl @buildtoolver@`.

## Dependencies
`lib/common.sh`, `lib/config.sh`, many subcommand libraries under `lib/` (aur/auth/build/db/issue/license/release/repo/search/version).

## Integration Role
Top-level CLI façade and compatibility bridge across packaging automation features.

## Risks
- Runtime behavior depends on availability/health of many sourced modules.
- Invalid command handling is strict and exits early.

## Study Notes
This file is intentionally thin; functional depth lives in subcommand libraries.
