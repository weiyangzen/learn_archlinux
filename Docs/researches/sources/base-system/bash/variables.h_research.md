# Research: `sources/base-system/bash/variables.h`

## Purpose
`variables.h` defines Bash's variable model and public API surface for variable/function management. It provides core structs, attribute flags, access macros, and function declarations consumed across the shell.

## Important symbols and config
- Structures:
- `VAR_CONTEXT`: scoped variable context with `up/down` links and hash table.
- `SHELL_VAR`: name/value/export cache plus dynamic getter/assign hooks, attributes, and context id.
- Attribute taxonomy:
- User attrs (`att_exported`, `att_readonly`, `att_integer`, `att_local`, `att_nameref`, case-mod attrs, etc.).
- Internal attrs (`att_invisible`, `att_noassign`, `att_imported`, `att_regenerate`, temp-scope attrs).
- Scope attrs (`att_tempvar`, `att_propagate`).
- Macros for state checks and mutation: `exported_p`, `readonly_p`, `array_p`, `nameref_p`, `VSETATTR`, `VUNSETATTR`, export-string helpers.
- Safety constants and helpers: `NAMEREF_MAX`, `ASSIGN_DISALLOWED`, local-variable option flags (`MKLOC_*`).
- Public externs for global state: contexts, function/temp hash tables, exported environment, positional parameter state, shell level.

## Dependencies
- Pulls type/collection layers from `array.h`, `assoc.h`, `hashlib.h`, `conftypes.h`.
- Uses shared shell types (`COMMAND`, `FUNCTION_DEF`, `WORD_LIST`, `ARRAY`, `HASH_TABLE`, `pid_t`, etc.) expected from wider include graph.

## Integration role
- Contract file for `variables.c` and all callers in builtins/parser/execution that inspect or mutate shell variables.
- Encodes semantics via macros, so policy is partially declarative at call sites (e.g., invisibility, export invalidation, readonly checks).
- Serves as a compatibility boundary for optional features with `#if`-guarded API declarations.

## Risks and sharp edges
- Macro-heavy API can obscure side effects (notably export invalidation and attribute updates).
- Bitmask overlap and conditional compilation increase risk of misapplied attrs in downstream code.
- Many declarations assume global mutable state; accidental misuse can create hard-to-trace cross-module effects.

## Study notes
- Start by mapping attributes into three buckets: user-visible, internal bookkeeping, scope/temp behavior.
- Follow exported function families by lifecycle: lookup -> bind -> unset -> context push/pop -> environment synthesis.
- Keep `SHELL_VAR.value` polymorphism in mind (`char*`, `COMMAND*`, `ARRAY*`, `HASH_TABLE*` by attrs).
