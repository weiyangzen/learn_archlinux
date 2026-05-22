# deps.h Research

## Purpose
Declares internal dependency utility interfaces used by sync/transaction logic.

## Important Symbols And Config
- `_alpm_dep_dup`
- `_alpm_sortbydeps`
- `_alpm_recursedeps`
- `_alpm_resolvedeps`
- `_alpm_depcmp_literal`, `_alpm_depcmp_provides`, `_alpm_depcmp`
- Include guard: `ALPM_DEPS_H`

## Dependencies
- Includes `db.h`, `sync.h`, `package.h`, `alpm.h`.

## Integration Role
- Shared internal contract for dependency operations.

## Risks
- Functions use mutable list pointers heavily; caller misuse can corrupt transaction planning state.

## Study Notes
- Provides the map of dependency pipeline entry points without implementation details.
