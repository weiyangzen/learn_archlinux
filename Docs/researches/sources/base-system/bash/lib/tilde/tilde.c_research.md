# Research: sources/base-system/bash/lib/tilde/tilde.c

## Purpose
Core implementation of tilde expansion used by Readline/Bash (`~`, `~/`, `~user`, and context-specific prefixed/suffixed forms).

## Important Symbols / Config
- Public hook variables:
- `tilde_expansion_preexpansion_hook`: custom resolver before passwd lookup.
- `tilde_expansion_failure_hook`: fallback resolver when standard lookup fails.
- Prefix/suffix controls:
- `tilde_additional_prefixes` defaults to `{ " ~", "\t~" }`.
- `tilde_additional_suffixes` defaults to `{ " ", "\n" }`.
- Public APIs:
- `tilde_expand(const char *string)`: scans and expands all eligible tilde words in a string.
- `tilde_expand_word(const char *filename)`: expands a single tilde-prefixed token.
- Internal helpers: `tilde_find_prefix`, `tilde_find_suffix`, `isolate_tilde_prefix`, `glue_prefix_and_suffix`.
- External dependencies declared: `sh_get_home_dir`, `sh_get_env_value`.

## Dependencies
- libc/string/memory operations; passwd DB (`getpwnam`, optionally `endpwent`).
- `xmalloc.h` allocator helpers unless compiled in `TEST`/`STATIC_MALLOC` modes.
- Platform conditionals for `__MSDOS__`, `_WIN32`, `__CYGWIN__` alter path and home handling.

## Integration Role
This is the functional center of `libtilde.a`. Callers (Readline/Bash) can customize expansion grammar and resolution behavior through global hook/prefix/suffix variables while relying on default POSIX passwd/home semantics.

## Risks
- Global mutable hook and prefix/suffix pointers are process-wide and not thread-safe.
- Uses legacy passwd APIs and global state (`endpwent`), which can interact poorly in multithreaded environments.
- Ownership expectations are subtle: hook functions must return malloc-allocated strings.
- Contains disabled `tilde_find_word` API block (`#if 0`), indicating historical interface drift.
- Test harness uses `gets` (inside `#if TEST`), unsafe if enabled for ad hoc builds.

## Study Notes
- Confirm where this repo sets `tilde_additional_prefixes/suffixes` (Bash typically adds `=~` and `:~` forms).
- Check whether wrappers for `sh_get_*` map to Bash internals or to `shell.c` in this tree’s build variant.
- For modernization work, isolate globals behind context objects or locking.
