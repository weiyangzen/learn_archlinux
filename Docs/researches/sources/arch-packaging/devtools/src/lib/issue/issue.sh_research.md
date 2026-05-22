# Research: `issue.sh`

## Purpose
Top-level dispatcher for `pkgctl issue` subcommands. It validates command selection and sources the matching module lazily.

## Important Symbols / Config
- `pkgctl_issue_usage`: documents supported subcommands.
- `pkgctl_issue`: dispatch routine.
- Supported commands:
  - `close`, `comment|note`, `create`, `edit|update`, `list`, `move`, `reopen`, `view`.
- Tracks expanded command text in `_DEVTOOLS_COMMAND` for downstream usage/help.

## Dependencies
- Relies on `_DEVTOOLS_LIBRARY_DIR` and dynamic `source` of subcommand files.
- Uses shared `die` error function from common library (expected preloaded by caller environment).

## Integration Role
Acts as the composition point for all issue lifecycle operations in this folder; keeps startup light by loading only the requested module.

## Risks
- Behavior depends on consistent sourcing context (functions like `die` must exist).
- Any subcommand source failure at runtime breaks command execution immediately.

## Study Notes
- Straightforward command router; aliases (`update`, `note`) are normalized by path selection rather than separate implementations.
