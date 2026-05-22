# Research: sources/base-system/bash/lib/readline/compat.c

## Purpose
Provides backward-compatible wrapper symbols for older Readline API names that now map to `rl_*` prefixed functions.

## Important Symbols / Config
- Wrapper exports include:
  - `free_undo_list` -> `rl_free_undo_list`
  - `maybe_replace_line` / `maybe_save_line` / `maybe_unsave_line`
  - `ding`, `crlf`, `alphabetic`
  - completion aliases: `completion_matches`, `username_completion_function`, `filename_completion_function`

## Dependencies
- Depends on core implementations from other Readline units via extern declarations.
- Includes `rlstdc.h` and `rltypedefs.h` for consistent function pointer/types.

## Integration Role
Preserves source compatibility for applications/extensions compiled against legacy non-prefixed API names.

## Risks
- Thin wrappers can hide deprecation; callers may continue using old names indefinitely.
- If target `rl_*` signatures evolve, wrappers must be kept aligned to avoid ABI issues.

## Study Notes
- Simple pass-through implementation, no additional logic.
- Useful indicator that this subtree still values legacy API continuity.
