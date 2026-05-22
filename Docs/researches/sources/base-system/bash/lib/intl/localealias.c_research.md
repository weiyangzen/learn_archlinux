# Research: sources/base-system/bash/lib/intl/localealias.c

## Purpose
Resolves locale name aliases to canonical locale names by loading and querying `locale.alias` files.

## Important Symbols / Config
- `_nl_expand_alias(const char *name)`: public resolver.
- `read_alias_file(...)`: parses `<path>/locale.alias`.
- `extend_alias_table()`, `alias_compare(...)`: table growth and sort/lookup comparator.
- Global pools: `map` (`struct alias_map[]`) and `string_space` arena.
- Search strategy uses `LOCALE_ALIAS_PATH` components one by one.

## Dependencies
- `gettextP.h`, relocation support (`relocate2`), standard I/O/string/alloca.
- `qsort` + `bsearch` for case-insensitive alias lookup.
- Optional libc locking (`__libc_lock_*`) in `_LIBC` builds.

## Integration Role
Supplies alias expansion used before locale-sensitive catalog lookup, making locale identifiers robust to user/system variants.

## Risks
- Memory grows monotonically as alias files are loaded; no shrinking.
- Fixed 400-byte read buffer truncates long lines (remaining bytes skipped deliberately).
- Non-libc builds rely less on locking discipline around shared global state.

## Study Notes
- Parser intentionally only cares about first two tokens per non-comment line.
- After any additions, table is re-sorted to keep binary search valid.
