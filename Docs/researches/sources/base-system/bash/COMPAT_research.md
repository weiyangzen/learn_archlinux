# Research: sources/base-system/bash/COMPAT

## Purpose
Detailed compatibility-change record across Bash versions (up to 5.3 in this copy), plus guidance on compatibility-level controls (`compatNN`, `BASH_COMPAT`).

## Important Symbols / Config
- Enumerates behavioral deltas (items 1–69), covering parsing, expansion, job control, POSIX mode, `test`, `bind`, `unset`, here-doc handling, etc.
- Shell compatibility mechanisms:
  - Legacy shopt flags: `compat31` ... `compat44`.
  - Preferred variable for modern versions: `BASH_COMPAT`.
  - Newer tiers: `compat50`, `compat51`, `compat52` behavior toggles.
- Repeated references to interaction with `set -e`, `set -u`, locale collation, and POSIX interpretations.

## Dependencies
- Depends on parser/expansion/readline internals and POSIX-mode logic in Bash runtime.
- Couples strongly to user scripts that rely on older semantics.

## Integration Role
- Migration guide for script maintainers upgrading between major Bash versions.
- Contract document for maintainers deciding default behavior versus compatibility fallback.

## Risks
- Script regressions if version upgrades are performed without checking affected compatibility items.
- Overuse of compatibility levels can mask required script modernization and create hidden behavior coupling.
- Some listed workarounds are version-specific and can become stale.

## Study Notes
- `COMPAT` is effectively a high-value regression checklist.
- `BASH_COMPAT` should be treated as controlled technical debt during migration, not a permanent default.
