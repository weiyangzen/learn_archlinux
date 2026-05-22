# Research: sources/base-system/bash/builtins/alias.def

Purpose: Defines generated `alias.c` implementation for `alias` and `unalias` builtins.

Important symbols/config:
- `alias_builtin`, `unalias_builtin`.
- Option parsing through `internal_getopt`; flags `-p` for `alias`, `-a` for `unalias`.
- `AL_REUSABLE` controls reusable output format.

Dependencies:
- Compile gated by `#if defined (ALIAS)`.
- Uses alias subsystem APIs: `all_aliases`, `find_alias`, `add_alias`, `remove_alias`, `delete_all_aliases`.
- Shared builtin helpers: `sh_notfound`, `builtin_usage`, `sh_chkwrite`.

Integration role:
- CLI layer over global alias table (`aliases`) with POSIX-sensitive output style (`posixly_correct`).
- Participates in builtin option conventions via `bashgetopt` and `common.h` helpers.

Risks:
- Mutates input token around `name=value` split (`name[offset] = '\0'`), so callers rely on normal shell word-lifetime semantics.
- Error aggregation can return failure after partial success in mixed argument lists.

Study notes:
- Useful reference for standard builtin pattern: parse options, adjust `list = loptend`, perform action, normalize return code.
