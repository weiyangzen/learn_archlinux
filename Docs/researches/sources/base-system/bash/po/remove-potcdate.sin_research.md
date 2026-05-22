# Research: `sources/base-system/bash/po/remove-potcdate.sin`

## Purpose
Sed script to remove exactly the first `"POT-Creation-Date: ..."` header line from a POT file, preserving any later matching lines.

## Important Symbols / Config
- Match target: `^"POT-Creation-Date: .*"$`.
- Control flow uses hold space as state:
  - First match: hold space empty -> delete line (`d`).
  - Subsequent matches: hold space non-empty -> keep line unchanged.
- Labels/branches: `:a`, `:b`, `ta`, `bb` manage first-vs-following occurrence logic.

## Dependencies
- Requires POSIX-like `sed` behavior with hold space and branch commands.
- Used in gettext template normalization workflows where volatile timestamp fields should be removed for reproducibility/diff stability.

## Integration Role
- Build hygiene utility in Bash `po/` toolchain.
- Helps avoid unnecessary VCS churn and noisy diffs when POT files are regenerated.

## Risks
- Pattern is strict; alternate formatting of `POT-Creation-Date` line will bypass removal.
- Sed dialect differences could affect branch semantics on nonstandard implementations.

## Study Notes
- Path: `sources/base-system/bash/po/remove-potcdate.sin`
- Size: `432` bytes
- Type: `ASCII text`
- SHA-256: `9a36cf3e93b6374521c81fa4f302350d3c04b95573f5570717284107689188e6`
- In-file comments clearly document the first-occurrence strategy via hold space state.
