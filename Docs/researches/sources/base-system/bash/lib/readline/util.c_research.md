# Research: sources/base-system/bash/lib/readline/util.c

## Purpose
Holds assorted utility functions used across Readline: character classification, abort/reset path, text copying and buffer growth, tilde-expand command binding, case-insensitive string utilities, tracing, and optional Linux audit reporting.

## Important symbols and config
- Character/word classification: `rl_alphabetic`, `_rl_walphabetic`, `_rl_allow_pathname_alphabetic_chars`.
- Control flow abort: `_rl_abort_internal`, `rl_abort`.
- Buffer helpers: `rl_copy_text`, `rl_extend_line_buffer`.
- User command helper: `rl_tilde_expand`.
- String utilities: `_rl_strindex`, `_rl_strpbrk`, `_rl_strnicmp`, `_rl_stricmp`, `_rl_strcaseeqn`, `_rl_charcasecmp`.
- Debug/audit: `_rl_trace*` (DEBUG), `_rl_audit_tty` (conditional audit support).

## Dependencies
- Core readline state and redisplay APIs.
- `tilde_expand` API from tilde subsystem.
- Optional kernel/audit headers in feature-guarded blocks.

## Integration role
Provides shared low-level helpers used by many modules and command handlers, reducing duplication in editing code.

## Risks
- `_rl_abort_internal` longjmps out of normal flow; callers must be resilient to non-local exit semantics.
- Conditional compilation (`DEBUG`, audit feature flags, multibyte) yields behavior differences across builds.
- Utility classification choices affect word motion/completion behavior globally.

## Study notes
- This file mixes generic helpers and platform/debug feature code; study by section rather than linearly.
