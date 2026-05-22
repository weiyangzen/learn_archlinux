# Research: sources/base-system/bash/lib/readline/tilde.c

## Purpose
Provides tilde expansion (`~`, `~user`) for Readline/Bash-style consumers, including custom prefix/suffix matching and application hooks for custom expansion logic.

## Important symbols and config
- Public entry points: `tilde_expand`, `tilde_expand_word`.
- Hook extension points: `tilde_expansion_preexpansion_hook`, `tilde_expansion_failure_hook`.
- Pattern controls: `tilde_additional_prefixes`, `tilde_additional_suffixes` with defaults allowing whitespace-triggered scanning.
- Internal parsing helpers: `tilde_find_prefix`, `tilde_find_suffix`, `isolate_tilde_prefix`, `glue_prefix_and_suffix`.

## Dependencies
- Environment/home providers: `sh_get_env_value("HOME")`, `sh_get_home_dir`.
- System account lookup: `getpwnam`/`passwd` (when available).
- Memory wrappers via `xmalloc`/`xrealloc`/`xfree`.

## Integration role
Used by completion/editing flows that need shell-like tilde semantics. Also supports bash-specific variants (e.g., alternate prefix/suffix behavior) through configurable arrays and hooks.

## Risks
- Username expansion depends on platform passwd APIs; behavior varies when unavailable.
- Hook-provided allocations must follow ownership expectations; misuse can leak or double-free in embedding code.
- Prefix/suffix scanning is string-based and can produce non-shell-token-aware expansions in unusual input grammars.

## Study notes
- `tilde_expand` performs iterative scan/replace over a full string.
- `tilde_expand_word` is the semantic core for a single tilde token.
