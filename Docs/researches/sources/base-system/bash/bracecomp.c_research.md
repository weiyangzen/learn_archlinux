# Research: sources/base-system/bash/bracecomp.c

## Purpose
Implements completion mode that collapses multiple filename matches into a single csh-style brace expression for insertion into the command line.

## Important symbols/config
- Compile gate: `#if defined (BRACE_EXPANSION) && defined (READLINE)`.
- Entry point: `int bash_brace_completion(int count, int ignore)`.
- Core helpers:
  - `string_gcd` computes common-prefix length.
  - `really_munge_braces` recursively builds nested brace expression.
  - `hack_braces_completion` sorts (multibyte-aware) and rewrites completion array.
- Temporarily overrides Readline function pointers (`rl_completion_entry_function`, `rl_attempted_completion_function`, `rl_ignore_some_completions_function`, quoting controls) and restores them post-call.

## Dependencies
- Readline internals/completion hooks.
- Bash memory/vector helpers (`xmalloc/xrealloc`, `strvec_len`, `sh_backslash_quote`).

## Integration role
- Exposed to readline as bindable function (`complete-into-braces` from `bashline.c`).
- Converts multiple candidate filenames into shell-parseable compact syntax while preserving required escaping.

## Risks
- Recursive string assembly can be expensive for large completion sets.
- Correctness depends on strict quoting behavior; mishandled escapes can yield syntactically invalid inserted text.
- Relies on temporary global Readline hook mutation; interruption mid-flow could leave transient inconsistency without proper restoration.

## Study notes
- The file is intentionally narrow in scope; most complexity is in recursive brace string construction.
- Good companion read with `braces.c` (runtime expansion) to understand producer/consumer semantics.
