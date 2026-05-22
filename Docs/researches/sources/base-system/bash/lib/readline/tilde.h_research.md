# Research: sources/base-system/bash/lib/readline/tilde.h

## Purpose
Declares the external API and configuration hooks for the tilde-expansion subsystem.

## Important symbols and config
- Hook type: `typedef char *tilde_hook_func_t (char *);`
- Hooks: `tilde_expansion_preexpansion_hook`, `tilde_expansion_failure_hook`.
- Custom match arrays: `tilde_additional_prefixes`, `tilde_additional_suffixes`.
- API functions: `tilde_expand`, `tilde_expand_word`, `tilde_find_word`.

## Dependencies
- C/C++ compatibility wrappers (`extern "C"`).
- No runtime logic; consumed by `tilde.c` and callers.

## Integration role
Defines the extension contract for consumers embedding Readline/libtilde behavior.

## Risks
- Declares `tilde_find_word`, but implementation in `tilde.c` is currently compiled out (`#if 0`), so external users should verify linkage/availability in their build variant.

## Study notes
- Small surface area; useful as canonical reference for supported customization points.
