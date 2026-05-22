# Research: sources/base-system/bash/lib/tilde/tilde.h

## Purpose
Public header for `libtilde` defining extension hooks, grammar customization globals, and primary tilde expansion APIs.

## Important Symbols / Config
- `typedef char *tilde_hook_func_t (char *);`
- Hook externs:
- `tilde_expansion_preexpansion_hook`
- `tilde_expansion_failure_hook`
- Grammar externs:
- `char **tilde_additional_prefixes`
- `char **tilde_additional_suffixes`
- API externs:
- `char *tilde_expand(const char *)`
- `char *tilde_expand_word(const char *)`
- `char *tilde_find_word(const char *, int, int *)` (declared, but implementation currently compiled out in `tilde.c`).
- Include guard `_TILDE_H_` and `extern "C"` for C++ compatibility.

## Dependencies
- No direct includes; depends on consumers providing compatible C runtime and linking with `libtilde` object code.

## Integration Role
Defines the contract consumed by Readline/Bash and any external embedding code. The header exposes both stable APIs and mutable global knobs that change expansion semantics at runtime.

## Risks
- Declares `tilde_find_word` though implementation is disabled; external callers may hit missing symbol/link failures if they rely on it.
- Hook signature takes mutable `char *`, encouraging in-place mutation assumptions though many call paths treat input as read-only semantics.
- Global variables as API surface complicate thread-safe embedding.

## Study Notes
- Audit downstream code for any reference to `tilde_find_word`; either enable implementation or remove declaration in sync.
- Document memory ownership in public docs (hooks and return values are expected to be heap-allocated/freeable).
